# DSA_Kit

Offline C++ data-structure and 8086-assembly answer generator. No model, no
internet, no install: Python 3.13 is bundled in `runtime/python/`.

## Use it

```
setup.bat      first run on a new PC        -> SETUP OK / NOT READY + reason
verify.bat     folder complete?             -> Result: READY
ask.bat        keyword or question -> files -> output\*.cpp
grade.bat      code you wrote -> score out of 10
```

Type `heap` and you get `output\template_heap.cpp` (the structure alone) plus
`output\scenario_heap.cpp` (the same structure on a worked example). Paste a
whole question and you get one `.cpp` named from its own words plus
`output\notes_<name>.txt` listing exactly what to change. Keywords never write
a notes file.

| what you type | what answers it | what you get |
|---|---|---|
| `heap`, `avl`, `graph bfs dfs`, `hashing`, `linked list` | `catalog.py` + `templates/` (29 templates, 7 examples) | two `.cpp` files, no notes |
| a full question with class name, capacity, operations | `spec_builder.py` | one `.cpp` + `notes_<name>.txt` |
| anything else (AVL, heap, hashing, graphs, 8086) | `library/`: BM25 over 146 verified files, narrowed by structure family | the matching complete program + notes |
| C++ you wrote | `grade.py` | score out of 10, missing items listed |

## How it works

- `catalog.py` maps a keyword to exactly one template and one example. 83 hand
  written phrasings and 174 generated ones route correctly; a whole question is
  never mistaken for a keyword.
- `answer.py` keeps the messy parts: stdin batching, `output/` naming from the
  question's own words, `_LAST.txt`, and dispatch between the three paths.
- `spec_builder.py` builds single-structure programs from the question text
  itself (class name, capacity, operations, guards), so the code carries the
  question's own identifiers.
- `notes_diff.py` diffs the question against the file that was chosen and
  writes only the differences: renames, capacity, type, sample values, missing
  operations with the method to paste, line numbers of the guards.
- `library/` holds 126 C++ and 20 assembly programs, each complete and
  compile-tested, each starting with a `KEYWORDS:` line. `library/INDEX.md` is
  the topic -> file map.
- `grade.py` compiles with `-Wall -Wextra`, runs `g++ -fanalyzer`, runs the
  program, then scores by weighted rules: class and private data, `main()`,
  named constants, no STL containers, at least two guarded error cases.
- `toolchain.py` finds a g++ that actually compiles and runs a probe (PATH,
  Code::Blocks, Dev-C++, MSYS2, MinGW); `grade.py` degrades to logic-only
  scoring when none works.

## Tests

```
python3 tools/template_test.py    377 checks: 36 programs compile clean and score 10.0,
                                  29 keywords -> exactly two files, 83 + 174 phrasings
python3 tools/output_test.py      14 checks on what lands in output/
python3 tools/stress_test.py      1280 questions end to end, scored by grade.py
python3 tools/package_test.py     232 files, stdlib intact, launchers guarded
python3 tools/launcher_test.py    every .bat points at a file that exists
python3 DSA_Kit/verify.py         runtime self check
```

## Size

App plus library: **0.4 MB**. Bundled Windows Python 3.13: **21 MB**. Zip:
about **11 MB**.

## Layout

```
ask.bat grade.bat setup.bat verify.bat
answer.py catalog.py spec_builder.py notes_diff.py notes_writer.py
grade.py toolchain.py setup_check.py verify.py
templates/        29 keyword templates
templates/examples/  7 worked examples
library/cpp/      126 verified C++ programs
library/asm/      20 verified 8086 programs
library/INDEX.md  topic -> file map
runtime/python/   bundled Python 3.13
output/           answers, notes, reports
```
