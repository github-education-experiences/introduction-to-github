# DSA_Kit

An offline answer machine for two papers: **Data Structures in C++** and **Assembly Language (8086)**.
No AI model, no engine, no internet, no installation. Python 3.13 is bundled in `runtime\`,
so a PC that has never seen Python still runs every launcher.

```
setup.bat      will THIS pc run it? (runtime, modules, library, compiler)
ask.bat      paste a question -> complete C++/assembly answer + exam notes
grade.bat      paste your own code -> compile, analyze, grade out of 10
verify.bat  verify the folder is ready (must say READY)
```

Each launcher uses `runtime\python\python.exe`, falls back to an installed `python`, then
`py -3`, and prints a plain explanation if none of the three exists - it never dies silently.

## What it does with a question

| Question shape | Path | What you get |
|---|---|---|
| **keywords only**: `heap`, `avl`, `graph bfs dfs`, `hashing`, `linked list` | `catalog.py` + `templates/` (29 templates, 7 scenarios) | **two** files: `template_<word>.cpp`, a finished program from line 1 to `main()` with every operation and no scenario, and `scenario_<word>.cpp`, a worked example of the same structure. No notes file. `heap` gives the heap structure, `heap sort` gives the sorting file; type `help` for the list |
| "stack / queue / linked list / BST / circular queue" + class name + capacity | `spec_builder.py` reads the question's own words | a program with *your* class name, *your* capacity, exactly the operations asked, checked against a requirement table |
| scenario with nodes, routes, distances, costs | `answer.py` parses the table and runs BFS / DFS / Dijkstra / cycle detection / Prim | the real numbers, embedded in a complete program that prints them |
| anything else (AVL, heap, hashing, graphs, 8086) | `library/` retrieval: BM25 over 142 verified files, narrowed by structure family | the matching complete answer |

Every answer comes with `output\notes_<answer>.txt`: a diff between your question and that
answer file - class name, capacity, data type, sample values and the operations your paper names
that the file lacks, each with its line number and the exact text to replace. It is not a generic
essay:
correct, scenario edits, what to delete, where the marks are, common losses, a spoken answer and
the typing order. `notes_writer.py` writes it from facts (line numbers read out of the generated file),
so it cannot invent anything.

## How matching works

`answer.py` classifies with cue words first (assembly cues, graph cues, container cues), then
`answer.py`'s `library_search` scores every library file against the question with stemmed TF-IDF and
a container/topic weight table, filtering assembly against C++, so a "linked list" question never
returns the 8086 answer. Vault files carry a `KEYWORDS:` header line which is weighted like the body.

## How checking works

`grade.py` compiles with `g++ -Wall -Wextra -fsyntax-only`, then `g++ -fanalyzer` (null
dereference, leaks, uninitialised values), then runs the program with stdin closed and a 6 second
timeout. On top of that it applies the marker's checklist - class named as the question says,
private data, constructor, no STL container, named capacity, overflow *and* underflow messages,
function length, indentation, comments - and prints `ESTIMATE: x.x / 10` plus a numbered fix list.
Exit code 2 when the estimate is under 7.

## Sizes

App + library: **0.4 MB**. Bundled Windows Python 3.13: **21 MB**. Zip: about **11 MB**.
Nothing else is needed at exam time - no installer, no PATH edits, no downloads.

## Files

```
ask.bat  answer.py  spec_builder.py  notes_writer.py      answering and notes
grade.bat  grade.py                            grading your own code
setup.bat  setup.py  verify.bat  verify.py   portability + readiness
runtime\python\   bundled CPython 3.13 for Windows (do not delete)
library/cpp/    126 verified C++ answers
library/asm/   20 verified 8086 answers
library/INDEX.md    question type -> file
output/          output: answers, notes, check_report.txt
```

See `README_FIRST.txt` for the exam-day steps.
