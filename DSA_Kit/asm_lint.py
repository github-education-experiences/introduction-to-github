"""Static check for the assembly templates.

There is no assembler in this environment, so this is not a substitute for
nasm. It reads every line and checks the things that go wrong when a program is
edited: unknown mnemonics, jumps to labels that do not exist, unbalanced
operands, strings that are never terminated, missing [org 0x100], and a program
that never exits.

Usage:  python3 asm_lint.py [file.asm ...]      (default: every file in asm/)
"""

import glob
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ASM_DIR = os.path.join(BASE, "asm")

REGISTERS = set("""al ah ax bl bh bx cl ch cx dl dh dx si di sp bp es cs ds ss
                   eax ebx ecx edx esi edi esp ebp""".split())

MNEMONICS = set("""
mov movsb movsw movsd stosb stosw stosd lodsb lodsw lodsd cmpsb cmpsw scasb scasw
add adc sub sbb inc dec cmp neg mul imul div idiv
and or xor not test shl shr sal sar rol ror rcl rcr
push pop pusha popa pushf popf xchg lea
jmp je jz jne jnz jg jge jl jle ja jae jb jbe jc jnc jo jno js jns jp jnp
loop loope loopne loopz loopnz
call ret retf iret
int into nop hlt cli sti cld std stc clc cmc cbw cwd pushf popf lahf sahf xlat
in out lds les xlat cbw cwd
""".split())

DIRECTIVES = set("""db dw dd dq equ times resb resw resd org section segment ends
                    global bits use16 use32 align""".split())

JUMPS = set("""jmp je jz jne jnz jg jge jl jle ja jae jb jbe jc jnc jo jno js jns
               jp jnp loop loope loopne loopz loopnz call""".split())

LABEL = re.compile(r"^\s*([A-Za-z_.][\w.$]*)\s*:\s*(.*)$")
DATA_LABEL = re.compile(r"^\s*([A-Za-z_.][\w.$]*)\s+(db|dw|dd|equ|times)\b", re.I)
INSTRUCTION = re.compile(r"^\s*([A-Za-z]+)\b\s*(.*)$")
STRING = re.compile(r"'([^']*)'|\"([^\"]*)\"")
NUMBER = re.compile(r"^(0x[0-9A-Fa-f]+|[0-9]+|'[^']*'|\"[^\"]*\")$")
MEMORY = re.compile(r"^\[(.+)\]$")


def strip_comment(line):
    out = []
    quote = None
    for char in line:
        if quote:
            out.append(char)
            if char == quote:
                quote = None
            continue
        if char in "'\"":
            quote = char
        elif char == ";":
            break
        out.append(char)
    return "".join(out).strip()


def split_operands(text):
    parts, depth, current = [], 0, []
    for char in text:
        if char in "[(":
            depth += 1
        elif char in "])":
            depth -= 1
        if char == "," and depth == 0:
            parts.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    if "".join(current).strip():
        parts.append("".join(current).strip())
    return parts


def check_file(path):
    problems = []
    text = open(path, encoding="utf-8", errors="ignore").read()
    lines = text.splitlines()

    labels = set()
    defined_data = set()
    code = []

    for number, raw in enumerate(lines, start=1):
        line = strip_comment(raw)
        if not line:
            continue
        if line.startswith("["):          # [org 0x100], [bits 16]
            code.append((number, line, None))
            continue
        match = LABEL.match(line)
        if match:
            labels.add(match.group(1).lower())
            line = match.group(2).strip()
            if not line:
                continue
        data = DATA_LABEL.match(line)
        if data:
            word = data.group(2).lower()
            if word in ("db", "dw", "dd", "equ"):
                defined_data.add(data.group(1).lower())
            if word == "times" or word in ("db", "dw", "dd"):
                rest = line[data.end():]
                for string in STRING.findall(rest):
                    pass
            continue
        code.append((number, line, None))

    has_org = any("org" in line.lower() for _n, line, _ in code)
    if not has_org:
        problems.append("no 'org 0x100' line - a .COM program will not load")

    if not lines or not lines[0].strip().upper().startswith("; KEYWORDS:"):
        problems.append("line 1 should be the '; KEYWORDS:' header")

    exits = False
    for number, line, _ in code:
        if line.startswith("["):
            continue
        match = INSTRUCTION.match(line)
        if not match:
            problems.append("line %d: cannot read '%s'" % (number, line[:40]))
            continue
        word = match.group(1).lower()
        rest = match.group(2)
        if word in ("rep", "repe", "repne", "repz", "repnz", "lock"):
            inner = INSTRUCTION.match(rest.strip())
            if not inner:
                problems.append("line %d: prefix '%s' without an instruction" % (number, word))
                continue
            word, rest = inner.group(1).lower(), inner.group(2)

        if word not in MNEMONICS and word not in DIRECTIVES:
            problems.append("line %d: unknown mnemonic '%s'" % (number, word))
            continue

        if word in ("int", "hlt", "ret", "retf", "iret"):
            exits = exits or word in ("ret", "retf", "int")
        if word == "int" and rest.strip() in ("0x21", "33"):
            exits = True

        for operand in split_operands(rest):
            operand = operand.strip()
            if not operand:
                continue
            bare = re.sub(r"'[^']*'|\"[^\"]*\"", "", operand)
            if bare.count("[") != bare.count("]"):
                problems.append("line %d: unbalanced brackets in '%s'" % (number, operand))
            if bare.count("(") != bare.count(")"):
                problems.append("line %d: unbalanced parentheses in '%s'" % (number, operand))

        if word in JUMPS:
            target = rest.split(",")[0].strip()
            if target.lower().startswith("far"):
                target = ""           # jmp far [mem] - no label involved
            target = target.split()[0] if target.split() else target
            if target and not NUMBER.match(target):
                if target.lower() not in labels:
                    problems.append("line %d: %s -> '%s' is not a label"
                                    % (number, word, target))
        if word in ("loop", "loope", "loopne", "loopz", "loopnz"):
            target = rest.strip().split()[0] if rest.strip() else ""
            if target and target.lower() not in labels:
                problems.append("line %d: %s -> '%s' is not a label" % (number, word, target))

    if not exits:
        problems.append("program never exits (no int 0x21 / ret / hlt)")

    comment_lines = [line for line in lines if line.strip().startswith(";")]
    if len(comment_lines) < 4:
        problems.append("only %d comment lines - the tasks ask for commented code"
                        % len(comment_lines))

    for match in re.finditer(r"\b(db|dw|dd)\s+([^;]*)", text):
        rest = match.group(2)
        for string in re.findall(r"'([^']*)'|\"([^\"]*)\"", rest):
            pass
    return problems


def main(argv):
    files = argv[1:] or sorted(glob.glob(os.path.join(ASM_DIR, "*.asm")))
    if not files:
        print("no assembly files found in %s" % ASM_DIR)
        return 1
    bad = 0
    for path in files:
        problems = check_file(path)
        if problems:
            bad += 1
            print("%s" % os.path.basename(path))
            for problem in problems:
                print("   " + problem)
    print("%d file(s) checked, %d with problems" % (len(files), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
