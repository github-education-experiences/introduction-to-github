"""Vault-only mode for Exam_AI.

Works with nothing but Python: no engine/, no model/, no internet.
It runs the same SQLite FTS5 search as ask.py, writes the full matching code
into matched_reference.txt and prints the best file on screen.

Use it as the guaranteed fallback if the llama.cpp engine or the model could
not be downloaded before exam day.
"""

import os
import re
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.join(BASE_DIR, "vault")
REF_PATH = os.path.join(BASE_DIR, "matched_reference.txt")


def build_index():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE VIRTUAL TABLE docs USING fts5(filename, content)")
    for root, _, files in os.walk(VAULT_DIR):
        for fname in files:
            if fname.endswith((".cpp", ".h", ".asm", ".txt", ".md")):
                with open(os.path.join(root, fname), "r", encoding="utf-8", errors="ignore") as handle:
                    conn.execute("INSERT INTO docs VALUES (?, ?)", (fname, handle.read()))
    return conn


def retrieve_top(conn, question, limit=3):
    tokens = re.findall(r"[a-zA-Z0-9_]{3,}", question.lower())
    stop = {
        "the", "and", "for", "with", "that", "from", "your", "use",
        "using", "write", "program", "implement", "given", "code", "find"
    }
    keywords = list(dict.fromkeys(t for t in tokens if t not in stop))[:15]
    if not keywords:
        return []
    fts_query = " OR ".join(keywords)
    return conn.execute(
        "SELECT filename, content FROM docs WHERE docs MATCH ? ORDER BY rank LIMIT ?",
        (fts_query, limit)
    ).fetchall()


def main():
    conn = build_index()
    print("=== EXAM AI - VAULT ONLY MODE (no model needed) ===")
    print("Paste the exam question, then type END on a new line:\n")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    question = "\n".join(lines).strip()
    if not question:
        return

    matches = retrieve_top(conn, question, limit=3)
    if not matches:
        print("[VAULT MATCH] None found. Re-read the question and add the data structure name.")
        return

    with open(REF_PATH, "w", encoding="utf-8") as handle:
        for index, (fname, content) in enumerate(matches, 1):
            print("[VAULT MATCH #%d] %s" % (index, fname))
            handle.write("=== MATCH #%d: %s ===\n%s\n\n" % (index, fname, content))

    print("")
    print("Best match, full verified code:")
    print("=" * 70)
    print(matches[0][1])
    print("=" * 70)
    print("")
    print("All matches saved to: %s" % REF_PATH)


if __name__ == "__main__":
    main()
