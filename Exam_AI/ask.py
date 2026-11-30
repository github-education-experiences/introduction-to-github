import os
import re
import sqlite3
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.join(BASE_DIR, "vault")
LLAMA_CLI = os.path.join(BASE_DIR, "engine", "llama-cli.exe")
MODEL_PATH = os.path.join(BASE_DIR, "model", "coder.gguf")

STOP_WORDS = {
    "the", "and", "for", "with", "that", "from", "your", "use", "using",
    "write", "program", "implement", "given", "code", "find", "are", "you",
    "this", "its", "can", "will", "must", "should", "each", "all", "any",
    "scenario", "note", "task", "question", "marks", "following"
}


def build_index():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE VIRTUAL TABLE docs USING fts5(filename, content)")
    for root, _, files in os.walk(VAULT_DIR):
        for fname in files:
            if fname.endswith((".cpp", ".h", ".asm", ".txt", ".md")):
                fpath = os.path.join(root, fname)
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    conn.execute("INSERT INTO docs VALUES (?, ?)", (fname, f.read()))
    return conn


def retrieve_top(conn, question, limit=2):
    tokens = re.findall(r"[a-zA-Z0-9_]{3,}", question.lower())
    keywords = list(dict.fromkeys(t for t in tokens if t not in STOP_WORDS))[:40]
    if not keywords:
        return []

    rows = []
    for count in (40, 15, 6):
        fts_query = " OR ".join(k + "*" for k in keywords[:count])
        try:
            rows = conn.execute(
                "SELECT filename, content FROM docs WHERE docs MATCH ? ORDER BY rank LIMIT ?",
                (fts_query, limit)
            ).fetchall()
        except sqlite3.Error:
            rows = []
        if rows:
            return rows
    return rows


def run_model(prompt, out_path, extra_flags):
    cmd = [LLAMA_CLI] + extra_flags + [
        "-m", MODEL_PATH,
        "-p", prompt,
        "-n", "900",
        "--temp", "0.15",
        "-c", "8192",
        "--no-display-prompt"
    ]
    printed = 0
    with open(out_path, "w", encoding="utf-8") as out_file:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            errors="replace"
        )
        for ch in iter(lambda: proc.stdout.read(1), ""):
            print(ch, end="", flush=True)
            out_file.write(ch)
            printed += 1
        proc.wait()
    return printed, proc.returncode


def main():
    conn = build_index()
    print("=== OFFLINE EXAM AI + VAULT READY ===")
    print("Paste exam question or skeleton (type END on a new line):\n")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    question = "\n".join(lines).strip()
    if not question:
        return
    if len(question) > 6000:
        print("[NOTE] Question is very long, using the first 6000 characters.")
        question = question[:6000]

    matches = retrieve_top(conn, question, limit=2)
    ref_path = os.path.join(BASE_DIR, "matched_reference.txt")
    context_snippet = ""

    if matches:
        with open(ref_path, "w", encoding="utf-8") as f:
            for idx, (fname, content) in enumerate(matches, 1):
                print(f"[VAULT MATCH #{idx}] {fname}")
                f.write(f"=== MATCH #{idx}: {fname} ===\n{content}\n\n")
        print(f"Saved full verified code to: {ref_path}\n")
        context_snippet = matches[0][1][:1600]
    else:
        print("[VAULT MATCH] None found - add the data structure name to the question.\n")
        print("Meanwhile, the complete vault is here:", VAULT_DIR, "\n")

    prompt = (
        f"### Verified Reference:\n{context_snippet}\n\n"
        f"### Exam Problem:\n{question}\n\n"
        f"### Complete Solution:\n"
    )

    out_path = os.path.join(BASE_DIR, "ai_output.txt")
    print("[GENERATING AI RESPONSE...]\n")

    # -no-cnv stops llama-cli from dropping into its own ">" chat prompt afterwards
    printed, code = run_model(prompt, out_path, ["-no-cnv"])
    if printed == 0 and code != 0:
        print("\n[NOTE] This llama-cli build does not know -no-cnv, retrying without it.\n")
        printed, code = run_model(prompt, out_path, [])

    if printed == 0:
        print("\n[!] The engine produced no output.")
        print("    Check that engine\\llama-cli.exe and model\\coder.gguf exist,")
        print("    and run selfcheck.bat.")
    else:
        print(f"\n\n[DONE] AI output also saved to: {out_path}")
        print("Open matched_reference.txt for the full verified code.")


if __name__ == "__main__":
    main()
