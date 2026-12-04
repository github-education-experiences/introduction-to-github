"""Keyword -> assembly program."""

import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASM_DIR = os.path.join(BASE_DIR, "asm")

CACHE = None


def load():
    """Every program as {file, title, keywords, text}, read from the folder."""
    global CACHE
    if CACHE is not None:
        return CACHE
    programs = []
    if os.path.isdir(ASM_DIR):
        for name in sorted(os.listdir(ASM_DIR)):
            if not name.endswith(".asm"):
                continue
            with open(os.path.join(ASM_DIR, name), encoding="utf-8", errors="ignore") as handle:
                text = handle.read()
            first = text.splitlines()[0] if text else ""
            keywords = first.split(":", 1)[1].strip() if ":" in first else ""
            title = ""
            for line in text.splitlines()[1:4]:
                if line.lower().startswith("; task"):
                    title = line.split(":", 1)[1].strip()
                    break
            programs.append({"file": name, "title": title or name,
                             "keywords": keywords, "text": text})
    CACHE = programs
    return CACHE


def program(entry):
    return entry["text"]


def catalogue():
    """(number, title, keywords) for the help screen."""
    return [(number, entry["title"], entry["keywords"])
            for number, entry in enumerate(load(), start=1)]


def normalise(text):
    """Lower case, strip punctuation, and fold plurals so 'interrupts' = 'interrupt'."""
    words = re.sub(r"[^a-z0-9]+", " ", text.lower()).split()
    folded = []
    for word in words:
        if len(word) > 4 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]
        folded.append(word)
    return " ".join(folded)


ASM_CUES = re.compile(
    r"\basm\b|\bassembly\b|\bnasm\b|\bdosbox\b|\bcoal\b|8086|8088|"
    r"\bint\s*0?x?(10|16|21)h?\b|interrupt|isr|ivt|interrupt vector|"
    r"display memory|video memory|video ram|0xb800|b800|"
    r"direct video|tty|dos service|bios|"
    r"print string|write string|scan code|scancode|keyboard|"
    r"cursor|attribute byte|boot sector|segment address|"
    r"bit manipulation|nibble|one bits|swap every pair|bit number|"
    r"\brotate\b|\brol\b|\bror\b|\brcl\b|\brcr\b|\bshl\b|\bshr\b|"
    r"\bsal\b|\bsar\b|carry flag|\badc\b|\bsbb\b|\bmask\b|\bcomplement\b|"
    r"\bbcd\b|\bparity\b|32-?bit|64-?bit|\b(ax|bx|cx|dx|si|di|bp)\b",
    re.I)


def looks_like_asm(text):
    """True when the request is asking for 8086 assembly, not C++."""
    return bool(ASM_CUES.search(text))


def strip_prefix(text):
    """'asm heap' / 'assembly: heap' -> 'heap'."""
    return re.sub(r"^\s*(asm|assembly|8086)\s*[:\-]?\s*", "", text, flags=re.I)


COMMON = set("""a an the of for to with using use by on in into and or
                program code write wap make create
                assembly asm 8086 coal nasm dosbox""".split())


def _weights():
    """How rare each keyword is: a word used by one program counts the most."""
    frequency = {}
    for entry in load():
        for word in set(normalise(entry["keywords"]).split() + normalise(entry["title"]).split()):
            frequency[word] = frequency.get(word, 0) + 1
    return frequency


WEIGHTS = None


def detect(text, floor=12):
    """Best assembly program for this text, or None."""
    global WEIGHTS
    if WEIGHTS is None:
        WEIGHTS = _weights()
    wanted = set(normalise(strip_prefix(text)).split())
    best, best_score = None, 0
    for entry in load():
        score = 0
        for word in set(normalise(entry["keywords"]).split()):
            if word in wanted and word not in COMMON:
                score += 100 // (1 + WEIGHTS.get(word, 1))
        for word in set(normalise(entry["title"]).split()):
            if word in wanted and word not in COMMON:
                score += 60 // (1 + WEIGHTS.get(word, 1))
        if score > best_score:
            best, best_score = entry, score
    return best if best_score >= floor else None
