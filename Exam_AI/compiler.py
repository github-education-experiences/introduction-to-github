"""Find a C++ compiler that really works on this PC.

Finding g++.exe is not enough. A half-installed MinGW (Code::Blocks 20.03 is
the usual culprit) starts g++.exe, which starts cc1plus.exe, which then cannot
load libmpc-3.dll and dies with a Windows message box:

    cc1plus.exe - System Error
    The code execution cannot proceed because libmpc-3.dll was not found

The same install usually still has the DLL somewhere in its tree - just not on
PATH - so this module probes every candidate by compiling a real file, and
gives each probe a PATH that contains every folder of that compiler's tree that
holds a runtime DLL.  The first compiler that survives the probe is the one
check.bat uses; the rest are reported with the exact reason they failed.
"""

import glob
import json
import os
import re
import shutil
import subprocess
import tempfile

if os.name == "nt":
    # A missing DLL in a child process opens a modal "System Error" box that
    # blocks the console until somebody clicks OK. Suppress it: we read the
    # exit code instead.
    try:
        import ctypes
        SEM_FAILCRITICALERRORS = 0x0001
        SEM_NOOPENFILEERRORBOX = 0x8000
        ctypes.windll.kernel32.SetErrorMode(
            SEM_FAILCRITICALERRORS | SEM_NOOPENFILEERRORBOX)
    except Exception:  # noqa: BLE001
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE_DIR, "runtime", "compiler.txt")

# DLLs that cc1plus.exe loads at run time. If the folder that holds them is not
# on PATH, the compiler dies before it reads a single line of code.
RUNTIME_DLLS = (
    "libmpc-3.dll", "libmpc++.dll", "libgmp-10.dll", "libmpfr-6.dll",
    "libisl-23.dll", "libisl-21.dll", "libisl-19.dll", "libwinpthread-1.dll",
    "libiconv-2.dll", "libintl-8.dll", "zlib1.dll",
)

HINT_PATTERNS = (
    r"C:\Program Files\CodeBlocks\MinGW\bin\g++.exe",
    r"C:\Program Files (x86)\CodeBlocks\MinGW\bin\g++.exe",
    r"C:\Program Files\CodeBlocks\MinGW64\bin\g++.exe",
    r"C:\Program Files (x86)\CodeBlocks\MinGW64\bin\g++.exe",
    r"C:\CodeBlocks\MinGW\bin\g++.exe",
    r"C:\Program Files\Dev-Cpp\*\bin\g++.exe",
    r"C:\Program Files (x86)\Dev-Cpp\*\bin\g++.exe",
    r"C:\Dev-Cpp\*\bin\g++.exe",
    r"C:\msys64\*\bin\g++.exe",
    r"C:\MinGW\bin\g++.exe",
    r"C:\mingw32\bin\g++.exe",
    r"C:\mingw64\bin\g++.exe",
    r"C:\TDM-GCC-64\bin\g++.exe",
    r"C:\TDM-GCC*\bin\g++.exe",
    r"C:\Program Files\mingw-w64\*\bin\g++.exe",
    r"C:\Program Files (x86)\mingw-w64\*\bin\g++.exe",
    r"C:\Strawberry\c\bin\g++.exe",
    r"C:\ProgramData\chocolatey\bin\g++.exe",
    r"C:\ProgramData\mingw64\*\bin\g++.exe",
)


def _unique(items):
    seen = []
    for item in items:
        if item and item not in seen:
            seen.append(item)
    return seen


def candidates():
    """Every g++/clang++ worth probing, most likely first."""
    found = []
    custom = os.environ.get("EXAM_AI_CXX", "").strip().strip('"')
    if custom and os.path.isfile(custom):
        found.append(custom)
    for name in ("g++", "g++.exe", "clang++", "clang++.exe"):
        path = shutil.which(name)
        if path:
            found.append(path)
    for pattern in HINT_PATTERNS:
        for path in sorted(glob.glob(pattern)):
            if os.path.isfile(path):
                found.append(path)
    # A Code::Blocks install that sits somewhere else entirely.
    for root in (r"C:\Program Files", r"C:\Program Files (x86)", r"C:\\"):
        try:
            for name in os.listdir(root):
                if "codeblock" in name.lower() or "dev-cpp" in name.lower() \
                        or "mingw" in name.lower():
                    for path in glob.glob(os.path.join(root, name, "**", "g++.exe"),
                                          recursive=True):
                        found.append(path)
        except OSError:
            continue
    clean = []
    for path in found:
        if "\\\\" in path or not path:
            continue
        if path not in clean:
            clean.append(path)
    return clean


def dll_dirs(exe):
    """Folders in the compiler's own tree that contain the DLLs cc1plus needs.

    The walk is bounded to three levels below the install root: a full scan of
    C:\\Program Files would take minutes and find nothing useful.
    """
    folder = os.path.dirname(exe)
    if os.name != "nt":
        return [folder]
    root = os.path.dirname(folder)
    found = [folder]
    for current, dirs, _names in os.walk(root):
        depth = current[len(root):].count(os.sep)
        if depth >= 3:
            dirs[:] = []
            continue
        try:
            if set(os.listdir(current)) & set(RUNTIME_DLLS):
                found.append(current)
        except OSError:
            continue
    clean = []
    for path in found:
        if "\\\\" in path or not path:
            continue
        if path not in clean:
            clean.append(path)
    return clean


def environment(exe):
    """Environment for a compile: the compiler's DLL folders go first on PATH."""
    env = dict(os.environ)
    parts = dll_dirs(exe)
    env["PATH"] = os.pathsep.join(parts + [env.get("PATH", "")])
    return env


def link_variants(exe):
    """Flag sets that make a produced .exe independent of MinGW's DLLs.

    Windows first: -static puts libstdc++ and libgcc inside the program, so it
    starts on a PC where C:\MinGW\bin is not on PATH. If an old MinGW rejects
    -static, the two -static-lib* flags do the same job, and the empty list is
    the last resort.
    """
    if os.name != "nt":
        return [[]]
    return [["-static"], ["-static-libgcc", "-static-libstdc++"], []]


def probe(exe, timeout=40):
    """Compile and run a tiny program. (ok, message)."""
    if not os.path.isfile(exe):
        return False, "not found"
    with tempfile.TemporaryDirectory() as folder:
        source = os.path.join(folder, "probe.cpp")
        binary = os.path.join(folder, "probe.exe" if os.name == "nt" else "probe")
        with open(source, "w", encoding="utf-8") as handle:
            handle.write("#include <iostream>\nint main(){ std::cout << \"ok\"; return 0; }\n")
        env = environment(exe)
        build = None
        for linker in link_variants(exe):
            flags = ["-std=c++11"] + linker + ["-o", binary, source]
            try:
                attempt = subprocess.run([exe] + flags, capture_output=True,
                                         text=True, timeout=timeout, env=env)
            except subprocess.TimeoutExpired:
                return False, "the compiler did not finish in %d seconds" % timeout
            if attempt.returncode == 0:
                build = attempt
                break
            build = attempt
        if build is None or build.returncode != 0:
            text = ((build.stderr or "") + (build.stdout or "")) if build else ""
            if "libmpc" in text.lower() or "libgmp" in text.lower():
                return False, "cc1plus cannot load its DLLs (libmpc-3.dll missing from PATH)"
            first = next((line for line in text.splitlines() if line.strip()), "")
            return False, first[:120] or "compile failed"
        try:
            run = subprocess.run([binary], capture_output=True, text=True, timeout=15,
                                 env=env)
        except (OSError, subprocess.TimeoutExpired) as error:
            return False, "compiled but could not start: %s" % error
        if run.returncode not in (0, None) and not run.stdout.strip():
            # 0xC0000135 = STATUS_DLL_NOT_FOUND: the exe needs a DLL that is not
            # on PATH (usually libstdc++-6.dll / libgcc_s_dw2-1.dll).
            missing = re.findall(r"([\w.+-]+\.dll)", (run.stderr or ""), re.I)
            reason = "compiled but the program cannot start"
            if run.returncode & 0xFFFFFFFF == 0xC0000135 or missing:
                reason += " (needs %s)" % (", ".join(missing[:2]) or "a MinGW runtime DLL")
            return False, reason
        if run.stdout.strip() != "ok":
            return False, "compiled but printed %r" % run.stdout[:40]
    return True, "tested"


def _load_cache():
    try:
        with open(CACHE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return None
    if data.get("ok") and os.path.isfile(data.get("exe", "")):
        return data
    return None


def _save_cache(data):
    try:
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
    except OSError:
        pass


def find_working(refresh=False, verbose=False):
    """{'ok', 'exe', 'dirs', 'tried'} - the first compiler that really compiles."""
    if not refresh:
        cached = _load_cache()
        if cached:
            return cached
    tried = []
    for exe in candidates():
        ok, message = probe(exe)
        tried.append({"exe": exe, "ok": ok, "message": message})
        if verbose:
            print("  %-60s %s" % (exe, "works" if ok else message))
        if ok:
            data = {"ok": True, "exe": exe, "dirs": dll_dirs(exe),
                    "message": "compiled and ran a test program", "tried": tried}
            _save_cache(data)
            return data
    data = {"ok": False, "exe": "", "dirs": [], "tried": tried,
            "message": fix_hint(tried)}
    return data


def fix_hint(tried=None):
    """What to tell a student whose compiler cannot run."""
    tried = tried or []
    broken = [item for item in tried if item["exe"]]
    lines = []
    if broken:
        lines.append("A compiler was found but it cannot run:")
        for item in broken[:4]:
            lines.append("   %s\n      -> %s" % (item["exe"], item["message"]))
        if any("libmpc" in item["message"] for item in broken):
            lines.append("")
            lines.append("That is a half-installed MinGW. Fix it in one of these ways:")
            lines.append("   1. Reinstall Code::Blocks WITH the compiler (codeblocks-20.03mingw-setup.exe)")
            lines.append("   2. Or install MSYS2 and run:  pacman -S mingw-w64-ucrt-x86_64-gcc")
            lines.append("   3. Then run setup.bat again - it tests the compiler, not just finds it.")
    else:
        lines.append("No g++ / clang++ was found on this PC.")
        lines.append("   The answer files still work; only the compile line of check.bat is skipped.")
        lines.append("   To get it too: install Code::Blocks (mingw build) or MSYS2, then setup.bat.")
    return "\n".join(lines)
