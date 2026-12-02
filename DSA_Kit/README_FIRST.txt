==========================================================
  DSA_Kit
==========================================================

RUN
  setup.bat    once per PC    SETUP OK / NOT READY and the reason
  verify.bat   folder check   Result: READY
  ask.bat      keyword or question, then END
  grade.bat    C++ you wrote  score out of 10

A KEYWORD WRITES
  output\template_<kw>.cpp    the complete program
  output\scenario_<kw>.cpp    same structure, worked example

A QUESTION WRITES
  output\<its words>.cpp      the answer
  output\notes_<words>.txt    what to change, line by line
  output\_LAST.txt            the newest pair

Python 3.13 is in runtime\python\. g++ is used by grade.bat only.

IF IT DOES NOT START
  python.exe not found       extract the whole zip again
  platform independent libs  runtime\python\python313.zip missing
  libmpc-3.dll / cc1plus     broken g++ on the PC; answers still work
  NOT READY                  a .py file is missing; extract again
  nothing on double click    move the folder to C:\DSA_Kit
==========================================================
