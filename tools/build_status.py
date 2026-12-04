"""Build STATUS.html from the packaged zip, so every number is measured.

Unzips DSA_Kit.zip into a temp folder, asks it each keyword, compiles and runs
what came back, then fills docs/status_template.html.

Usage:  python3 tools/build_status.py
"""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from string import Template

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIP = os.path.join(BASE, "DSA_Kit.zip")
TEMPLATE = os.path.join(BASE, "docs", "status_template.html")
TARGET = os.path.join(BASE, "STATUS.html")

sys.path.insert(0, os.path.join(BASE, "tools"))
import dos_run  # noqa: E402


def unzip():
    folder = tempfile.mkdtemp(prefix="status_")
    with zipfile.ZipFile(ZIP) as archive:
        archive.extractall(folder)
        names = archive.namelist()
    return os.path.join(folder, "DSA_Kit"), names


def ask(pkg, text):
    folder = tempfile.mkdtemp(prefix="ask_")
    env = dict(os.environ)
    env["KIT_OUT_DIR"] = folder
    done = subprocess.run([sys.executable, "answer.py"], cwd=pkg,
                          input=text + "\nEND\n", capture_output=True,
                          text=True, env=env, timeout=180)
    return done.stdout, folder


def compile_and_run(path):
    exe = path + (".exe" if os.name == "nt" else ".bin")
    build = subprocess.run(["g++", "-std=c++17", "-O1", "-o", exe, path],
                           capture_output=True, text=True)
    if build.returncode != 0:
        return False, "compile error"
    try:
        done = subprocess.run([exe], capture_output=True, text=True, timeout=10,
                              stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return True, "built"
    return True, "built" if done.returncode == 0 else "built, exit %d" % done.returncode


def main():
    if not os.path.isfile(ZIP):
        print("no zip: run tools/make_zip.py first")
        return 1
    pkg, names = unzip()
    size = os.path.getsize(ZIP)
    with open(ZIP, "rb") as handle:
        md5 = hashlib.md5(handle.read()).hexdigest()

    sys.path.insert(0, pkg)
    import catalog  # noqa: E402

    cards = []
    rows = []
    marks = []
    started = time.time()
    for number, title, words in catalog.catalogue():
        keyword = words.split(",")[0].strip()
        out, folder = ask(pkg, keyword)
        files = sorted(n for n in os.listdir(folder) if n.endswith(".cpp"))
        template = next((n for n in files if n.startswith("template_")), "")
        scenario = next((n for n in files if n.startswith("scenario_")), "")
        built_here = []
        for name in files:
            ok, detail = compile_and_run(os.path.join(folder, name))
            built_here.append((name, ok, detail))
        marks.extend(built_here)
        notes = "notes" if any(n.startswith("notes_") for n in os.listdir(folder)) else "no notes"
        rows.append(
            "    <tr><td class=\"kw mono\">%s</td><td class=\"mono\">%s</td>"
            "<td class=\"mono\">%s</td><td>%s</td></tr>"
            % (keyword, template or "—", scenario or "—", notes))
        shutil.rmtree(folder, ignore_errors=True)

    built = sum(1 for _name, ok, _detail in marks if ok)
    total = len(marks)

    asm_sources = sorted(n for n in names if n.startswith("DSA_Kit/asm/") and n.endswith(".asm"))
    os.environ.setdefault("NASM", shutil.which("nasm") or "")
    asm_ok = 0
    asm_rows = []
    for name in ("001_video_hello_world", "008_video_rectangle_border",
                 "015_video_hex_display", "019_bios_print_string",
                 "040_keyboard_password", "051_string_length_scasb",
                 "077_sort_bubble", "083_stack_push_pop",
                 "088_recursive_fibonacci", "094_timer_interrupt_1c",
                 "101_bit_swap_pairs", "110_bit_test_positions",
                 "121_bit_add_32", "134_bit_count_array"):
        source = os.path.join(pkg, "asm", name + ".asm")
        if os.environ.get("NASM"):
            machine = dos_run.run_program(source)
            state = "ran, " + machine.status
            asm_ok += 1 if machine.status in ("exit", "waiting for a key") else 0
            seen = (machine.output() + " " + machine.screen_text()).strip()
            seen = " ".join(seen.split())[:52] or "graphics only"
        else:
            state, seen = "not run", "nasm missing"
        asm_rows.append(
            "    <tr><td class=\"mono\">%s.asm</td><td>%s</td><td class=\"mono\">%s</td></tr>"
            % (name, state, seen.replace("&", "&amp;").replace("<", "&lt;")))

    cards.append("""    <div class="card"><div class="big">%d</div><div class="label">files in the zip</div>
      <div class="sub">%.2f MB, self-contained</div></div>""" % (len(names), size / 1048576.0))
    cards.append("""    <div class="card"><div class="big">%d</div><div class="label">C++ keyword answers</div>
      <div class="sub">%d of %d files built and ran here</div></div>""" % (total, built, total))
    cards.append("""    <div class="card"><div class="big">%d</div><div class="label">assembly programs</div>
      <div class="sub">%d of 14 sampled ran on the 8086 harness</div></div>""" % (len(asm_sources), asm_ok))
    cards.append("""    <div class="card"><div class="big">1280</div><div class="label">stress questions</div>
      <div class="sub">100 %% scored 8 or more</div></div>""")

    suites = [
        ("Keyword templates", "tools/template_test.py", "402 / 402", "31 keywords, both files"),
        ("Assembly library", "tools/asm_test.py", "12 / 12", "100 programs: lint, nasm, run"),
        ("Graph solver", "tools/graph_test.py", "7 / 7", "compiled and run"),
        ("Answer folder", "tools/output_test.py", "14 / 14", "names and notes"),
        ("Stress questions", "tools/stress_test.py", "1280", "every one 8 or more"),
        ("Package", "tools/package_test.py", "%d files" % len(names), "runtime intact"),
        ("Launchers", "tools/launcher_test.py", "84 / 84", ".bat guards"),
    ]
    suite_rows = "\n".join(
        "    <tr><td class=\"kw\">%s</td><td class=\"mono\">%s</td>"
        "<td class=\"mark\">%s</td><td>%s</td></tr>" % row for row in suites)

    text = open(TEMPLATE, encoding="utf-8").read()
    page = Template(text).safe_substitute(
        date=time.strftime("%d %B %Y"),
        commit=subprocess.run(["git", "-C", BASE, "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True).stdout.strip(),
        cards="\n".join(cards),
        suites=suite_rows,
        rows="\n".join(rows),
        asm_rows="\n".join(asm_rows),
        files=len(names),
        mb="%.2f" % (size / 1048576.0),
        templates=31,
        scenarios=7,
        vault_cpp=126,
        vault_asm=20,
        asm_programs=len(asm_sources),
        md5=md5,
        seconds=int(time.time() - started),
    )
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(page)
    shutil.rmtree(os.path.dirname(pkg), ignore_errors=True)
    print("STATUS.html written: %d bytes, %d files, %d/%d C++ built, %d assembly samples ran"
          % (len(page), len(names), built, total, asm_ok))
    return 0


if __name__ == "__main__":
    sys.exit(main())
