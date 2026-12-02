# Stress test report - 30 Nov 2026

Package tested: `Exam_AI.zip` (7.00 MB, 191 files, md5 `1c7313c69d5a516395ed7c234fec3327`)
Commit: `411abd2` on branch `arena/f95ca5dc-introduction-to-github`
Drive link: https://drive.google.com/file/d/1Ydc1sfxNBHAqFE_1rdHnZRQFqbXfnQtm/view?usp=drivesdk

## 1. Question routing and answer quality

`tools/stress_test.py` builds 1,280 questions and runs every one through the real
solver, then compiles and grades the answer it produced.

| Measure | Result |
|---|---|
| Questions | 1,280 (1,260 C++ vault scenarios + 14 generated-answer + 6 assembly) |
| Right topic first | 1,280 / 1,280 - 100.0 % |
| Answer scores >= 8/10 | 1,280 / 1,280 - 100.0 % |
| Answer scores 10/10 | 1,280 / 1,280 - 100.0 % |
| Same exact file first | 1,009 / 1,280 - 78.8 % (the rest are another scenario of the same template) |

`tools/rubric_eval.py` (graded per rubric item) gives 634 cases, mean 10.00,
min 10.00, 100 % at 7/10 or better.

## 2. Vault

* 126 C++ programs, 34 topics, all 10.0/10 under `check.py`.
* All 126 compile with `g++ -std=c++17 -Wall -Wextra` with zero warnings.
* 20 assembly programs, each with its expected output documented.

## 3. Clean-folder audit (fresh unzip, as a new PC would see it)

* `setup.py` -> `SETUP OK`, `selfcheck.py` -> `Result: READY`.
* No absolute paths (`/home/...`, `C:\Users\...`) anywhere in shipped files.
* All four `.bat` launchers are pure CRLF, no stray LF.
* Bundled `runtime/python/python.exe` present; solver runs with no system Python.
* Ten sample questions routed correctly (heap sort, Dijkstra, linear probing,
  AVL, adjacency-list BFS, queue from two stacks, 8086 recursion, plain stack,
  plain queue, comparison question).
* `answers\` is cleaned at the start of each run, so it only ever holds the
  current answer and its notes.

## 4. Fixed during this pass

1. Family routing rewritten so the container word beats the storage word
   ("undo stack built with linked nodes" was matched to a linked list).
2. `priority ... queue` / `triage` wording now reaches the priority-queue files.
3. "Balanced" only means AVL when the question also talks about trees.
4. Bracket / infix / postfix questions go to the stack files again.
5. Loop-detection questions no longer hit the graph cycle files.
6. Assembly questions can no longer be answered with generated C++.
7. Generated stack/queue/list/BST answers now carry two teaching comments and
   score 10.0 instead of 8.5-9.6.
8. Full rebuild now deletes stale vault files (two files had shared a number).
9. Heap sort added (4 programs) because "heap sort the array" was landing on a
   heap class instead of a sort.
10. Comparison and theory questions go to the notes instead of being answered
    with a made-up program.

## 5. Known limits

* Theory / "difference between" questions return the relevant program plus the
  notes; there is no written essay answer.
* A question that does not name the structure at all ("arrange these numbers")
  is matched by keyword; naming the structure always wins.
* `check.py` stops at 8.75 when a program has no `const int` size and fewer
  than two comments - that is deliberate, those are the real marking rules.
* The assembly paper itself (the second paper) is not built yet; the 20
  assembly answers that exist are already wired into the solver.

## 6. Answer folder and question-specific notes (second pass)

The old solver wrote every generated answer to the same name
(`answer_1_stack_array.cpp`), deleted the folder at the start of each run, and
on the vault path printed the program without ever saving a file. That is what
made the folder look "fucked up": answers overwrote each other, and sometimes
no file appeared at all.

What it does now:

* every answer is saved as a real file named from the question
  (`queue_array_hospital_patient_queue_patientqueue.cpp`), so a second question
  never touches the first answer, and nothing is deleted at start-up;
* the vault path saves the chosen program too, with the right extension
  (`.cpp` / `.asm`);
* asking the same question twice reuses its file instead of making a copy;
* `answers\_LAST.txt` always points at the newest answer and its notes.

The notes are no longer a per-family essay. `diffnotes.py` compares the pasted
question with the produced file and prints only differences, with line numbers
and the exact text to replace:

    CLASS NAME   your question: EmployeeTree / this file: EmployeeIndex
                 change line 23 ... also lines 183, 188, 249 ...
    CAPACITY     your question: 50 / this file: TABLE_SIZE = 11 (line 8)
    DATA TYPE    int -> string, with the lines that use it
    NAME         display -> this file calls it print() (241), wrapper given
    MISSING OPS  deleteAt - paste this method (from a verified file, same
                 structure and same type), or one-line wrapper when a synonym
                 already exists
    SAMPLES      the file inserts 104, 215 ... your paper says 7, 3, 9

Assembly answers get an assembly note (messages, data, procedures with line
numbers) and comparison questions get a written comparison table instead of a
program pretending to answer them.

`tools/answers_test.py` runs 12 questions plus three folder rules and checks
every one of them: one file per question, correct extension, notes present, no
generic text, every cited line number inside the file, every quoted line equal
to the real line, no overwrite between different questions, and a friendly
message on empty input. Result: **14 / 14 checks pass**, with the 1,280-question
routing test still at 100 % / 100 % at 10/10 afterwards.

## 7. Packaging failure found on the user's PC (fixed)

The zip that was handed over could not run at all. The message on screen was
`Could not find platform independent libraries <prefix>`, and `setup.bat`
printed it too.

Cause: `tools/make_zip.py` skipped every `*.zip` file while packing, and
`runtime/python/python313.zip` **is** the Python standard library. The runtime
shipped with its interpreter but without `os`, `re`, `json`, `sqlite3` and
everything else, so it could not start a single script. The Linux-side tests
never caught it because they ran on the system Python, not the bundled one.

Fixes in this build:

* `make_zip.py` keeps `python313.zip` (and no longer skips `.zip` at all) -
  the package is 10.56 MB now, 33 runtime files instead of 32;
* `setup.py` checks `python313.zip` by name and fails loudly if it is missing;
* all four `.bat` launchers now run `python.exe -c "import os, sys"` before
  using the bundled runtime, fall back to a system Python if that fails, and
  otherwise print the real cause and the fix instead of a Python traceback;
* `tools/package_test.py` refuses to call a build good unless the zip has the
  runtime, the stdlib (with the four modules we import), the 8 program files,
  CRLF launchers, the runtime guard in each launcher, >= 100 C++ and >= 15
  assembly answers, and every module imported by the shipped code present in
  the stdlib zip.

Second problem on that PC: `cc1plus.exe - System Error ... libmpc-3.dll was not
found`. That is a half-installed MinGW on the machine, not the folder - the
answers and notes never need a compiler. `compiler.py` now probes every g++
it can find by compiling and running a real file, puts the compiler's DLL
folders on PATH first (which repairs the common "DLL exists but is not on
PATH" case), caches the winner, and otherwise prints:

    A compiler was found but it cannot run:
       C:\Program Files\CodeBlocks\MinGW\bin\g++.exe
          -> cc1plus cannot load its DLLs (libmpc-3.dll missing from PATH)
    Fix: reinstall Code::Blocks with the compiler, or install MSYS2 ...

`setup.bat` reports "compiler works (tested)" or that block, and `check.bat`
still gives every logic mark when no compiler works.
