# DSA_Kit

C++ data structures and 8086 assembly, offline. Python 3.13 is bundled in
`runtime/python/`.

```
setup.bat    once per PC        -> SETUP OK / NOT READY + reason
verify.bat   folder complete?   -> Result: READY
ask.bat      keyword or question -> output\*.cpp or output\*.asm
grade.bat    code you wrote     -> score out of 10
```

| input | what answers it | output |
|---|---|---|
| a keyword (`heap`, `avl`, `graph bfs dfs`, `hashing`) | `catalog.py` + `templates/` | `template_<kw>.cpp` + `scenario_<kw>.cpp` |
| an assembly topic (`display memory hello world`, `print string`, `bit manipulation`, `swap the nibbles in each byte`) | `asm_catalog.py` + `asm/` | `asm_<words>.asm`, one complete program |
| a whole question | `spec_builder.py`, else `library/` | `<words>.cpp` + `notes_<words>.txt` |
| code you wrote | `grade.py` | score out of 10 and what is missing |

`help` lists the C++ keywords, `help asm` lists the assembly programs. Put
`asm` in front of any assembly topic (`asm count vowels`) when the words could
also mean a C++ program.

```
answer.py          keyword or question -> files
catalog.py         keyword -> C++ template
asm_catalog.py     keyword -> complete assembly program
asm_lint.py        checks an .asm file (labels, operands, exit)
spec_builder.py    program built from the question's own words
notes_diff.py      notes for a pasted question
notes_writer.py    notes for a built program
grade.py           compiles, runs, scores
toolchain.py       finds a g++ that works
templates/         31 keyword templates
templates/examples/ 7 worked examples
library/cpp/       126 C++ programs, KEYWORDS: on line 1
library/asm/       20 assembly programs (style reference)
asm/               134 complete assembly programs, KEYWORDS: on line 1
library/INDEX.md   topic -> file
runtime/python/    bundled Python 3.13
output/            everything written
```

Assembly output is a full program from `[org 0x100]` to `int 0x21`, comments
included. Build and run it with NASM in DOSBox:

```
nasm -f bin asm_display_memory_hello_world.asm -o hello.com
hello.com
```

Tests: `tools/template_test.py` (402), `graph_test.py` (7 graph questions,
compiled and run), `asm_test.py` (134 assembly programs), `output_test.py`
(14), `stress_test.py` (1280 questions), `package_test.py`, `launcher_test.py`
(84).
