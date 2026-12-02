==========================================================
  DSA_Kit
  C++ data structures and 8086 assembly, offline
==========================================================

WHAT IT DOES
  ask.bat     type a keyword (heap, avl, graph bfs dfs, hashing,
              linked list ...) or paste a whole question, then END.
              It writes .cpp files to output\.
  grade.bat   paste C++ you wrote yourself, or a file name, then END.
              It compiles it, runs it and scores it out of 10 with a
              list of what is still missing.
  setup.bat   checks that this PC can run the other two.
  verify.bat  same check, no compiler probe.

WHAT A KEYWORD GIVES YOU
  template_heap.cpp   the structure alone: class, private data, every
                      operation, and a main() that exercises each one.
                      No scenario data, no placeholder.
  scenario_heap.cpp   the same structure with a worked example on it.
  A keyword writes those two files and nothing else.

WHAT A FULL QUESTION GIVES YOU
  <words from the question>.cpp
            the answer for that question: the structure, the class
            name it asks for, its capacity, its operations.
  notes_<same name>.txt
            the differences between what you typed and what the file
            contains: names, capacity, data type, sample values,
            operations that are missing (with the method to paste),
            the line numbers of the guards, and a short explanation.
  output\_LAST.txt    points at the newest pair.

WHAT YOU NEED
  Nothing. Python 3.13 sits in runtime\python\. g++ is used only by
  grade.bat: without a compiler the compile and analyzer lines are
  skipped and the logic checks still run. Code::Blocks and Dev-C++
  compilers are found automatically, even when PATH was never set.

STEPS
  0. Extract the whole DSA_Kit.zip. Double click setup.bat. It ends
     with "SETUP OK" or "NOT READY" and the reason.
  1. Double click verify.bat. It must end with "Result: READY".
  2. Double click ask.bat, type a keyword or paste a question, END.
  3. Look in output\.

WHICH FILE IS WHICH
  ask.bat            question or keyword -> files in output\
  grade.bat          score code out of 10
  setup.bat          can this PC run it?
  verify.bat         is the folder complete?
  runtime\python\    bundled Python 3.13 (do not delete)
  answer.py          question -> answer
  catalog.py         keyword -> template
  spec_builder.py    builds a program from the question's own words
  notes_diff.py      writes NOTES for a pasted question
  notes_writer.py    notes for built programs
  grade.py           compiler + scoring rules
  toolchain.py       finds a g++ that works
  library\cpp\       126 complete C++ programs, KEYWORDS: on line 1
  library\asm\       20 complete 8086 programs
  library\INDEX.md   topic -> file map
  output\            everything the tool writes

SEVERAL QUESTIONS IN ONE RUN
  Type one question, END, then start ask.bat again. Every question
  gets its own file, named from its own words, so the second one
  never overwrites the first.

IF IT DOES NOT START
  "runtime is missing" / python.exe not found
      -> the folder was copied without runtime\. Extract DSA_Kit.zip
         again, all of it.
  "Could not find platform independent libraries"
      -> runtime\python\python313.zip is missing. That file is the
         Python standard library. Right click DSA_Kit.zip ->
         Extract All -> C:\, then run setup.bat from C:\DSA_Kit.
  "cc1plus.exe - System Error ... libmpc-3.dll was not found"
      -> the g++ on this PC is a half installed MinGW. It is not this
         folder: answers and notes need no compiler.
         Fix once, then setup.bat again:
           1. reinstall Code::Blocks WITH the compiler, or
           2. install MSYS2:  pacman -S mingw-w64-ucrt-x86_64-gcc
  "NOT READY - all program modules import"
      -> a .py file is missing or was renamed. Extract the zip again.
  Nothing happens on double click
      -> the folder sits in OneDrive or Program Files, or the zip is
         still blocked. Move it to C:\DSA_Kit, right click the zip ->
         Properties -> Unblock, then extract again.
  "Question type : code / theory" on a graph question
      -> the edge table was not recognised. Keep it in one of these
         shapes:   0 -> 1 (32)    /    0 1 32    /    1 0 A 1 B 32
  "No route found"
      -> the edge table is incomplete or points the wrong way. Paste
         the whole table.
==========================================================
