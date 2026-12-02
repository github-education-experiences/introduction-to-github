"""Exam notes writer.

The solver already knows everything a marker needs: what structure the question
asked for, which operations it demanded, whether the error cases are handled and
which requirement checks passed.  This module turns those facts into the
paragraphs a student can read in Notepad before the exam:

    what the program does, line by line
    why it is correct
    what to change when the scenario changes
    what to delete / never write
    how the marks are earned
    the mistakes that cost marks
    a 20 second spoken answer

Everything above is written by rules in this file - no model, no guessing, so it
cannot hallucinate.  If a tiny local model is installed, its only job is to add
one plain-English summary paragraph at the end, built from the same fact sheet.
When the model is missing or its answer fails the guard, the notes are still
complete.
"""

import os
import re
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_NAMES = ("llama-cli.exe", "llama-app.exe", "llama.exe", "llama-completion.exe",
                "llama-cli", "llama-app", "llama", "llama-completion")
RULE = "=" * 70


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def line_of(code, pattern):
    """1-based line number of the first line matching a regex, or 0."""
    for index, line in enumerate(code.splitlines(), 1):
        if re.search(pattern, line):
            return index
    return 0


def line_range_of(code, start_pattern, end_pattern="^\\s*\\}"):
    """(first, last) line numbers of a method/block, or (0, 0)."""
    start = line_of(code, start_pattern)
    if not start:
        return 0, 0
    lines = code.splitlines()
    for index in range(start - 1, len(lines)):
        if re.search(end_pattern, lines[index]):
            return start, index + 1
    return start, len(lines)


def _at(line):
    return "line %d" % line if line else "the class"


def _ops_sentence(spec):
    ops = spec.get("ops") or []
    if not ops:
        return "the operations the question named"
    if len(ops) == 1:
        return ops[0] + "()"
    return ", ".join(ops[:-1]) + " and " + ops[-1]


# ---------------------------------------------------------------------------
# per-structure knowledge
# ---------------------------------------------------------------------------

FAMILY_TEXT = {
    "stack": {
        "name": "stack",
        "rule": "last in, first out (LIFO)",
        "invariant": [
            "top stores the index of the last element pushed, so an empty stack is top = -1.",
            "push() checks isFull() first, then does data[++top] = value - the increment "
            "happens before the store.",
            "pop() checks isEmpty() first, takes data[top], then decrements - the read "
            "happens before the decrement.",
            "Because the index moves by one each time, the whole program is O(1) per "
            "operation and O(CAPACITY) memory, which is what an array based stack is "
            "supposed to be.",
        ],
        "delete": [
            "Do not add a second structure (queue, linked list, another stack class) - "
            "the question asked for one class.",
            "Do not use std::stack, std::vector or any STL container - the marker wants "
            "the array and the index written by hand.",
            "Do not leave the overflow / underflow branches silent (a bare return false) - "
            "the question says to print an error message.",
        ],
        "mistakes": [
            "initialising top to 0 instead of -1, which loses the first element or reads "
            "one slot past the data",
            "checking isFull() after writing instead of before, which overwrites memory",
            "returning the value but forgetting top--, so every pop returns the same item",
            "printing nothing on overflow, so the marker cannot see that the case is handled",
        ],
        "viva": "A stack is LIFO. The array holds the values and top is the index of the "
                "newest one, starting at -1 when empty. Push increments top then stores, "
                "pop reads then decrements, and both check isFull()/isEmpty() before "
                "touching the array so the program never leaves its own bounds.",
    },
    "queue": {
        "name": "circular queue",
        "rule": "first in, first out (FIFO)",
        "invariant": [
            "front is the index of the oldest element and rear the index of the newest; "
            "an empty queue has front = -1 (the count field makes this unambiguous).",
            "enqueue() moves rear with rear = (rear + 1) % CAPACITY, which is the whole "
            "point of a circular queue - the array is reused instead of shifting elements.",
            "dequeue() moves front the same way and decrements count, so front and rear "
            "wrap around independently.",
            "isEmpty() tests count == 0 and isFull() tests count == CAPACITY, which is "
            "simpler and safer than comparing front and rear directly.",
        ],
        "delete": [
            "Do not shift every element on dequeue - that turns an O(1) queue into O(n) "
            "and loses the circular-queue marks.",
            "Do not use std::queue or std::deque.",
            "Do not keep two different emptiness tests (front == rear and count == 0); "
            "pick count and use it everywhere.",
        ],
        "mistakes": [
            "forgetting % CAPACITY on rear, so the queue runs off the end of the array",
            "confusing full and empty when front == rear",
            "decrementing the wrong index in dequeue()",
            "not resetting front/rear to -1 when the queue becomes empty",
        ],
        "viva": "A circular queue keeps two indices, front and rear, and wraps both with "
                "modulo capacity so the array is reused. count tells empty from full "
                "without wasting a slot. Enqueue writes at rear then advances it; dequeue "
                "reads at front then advances it.",
    },
    "list": {
        "name": "singly linked list",
        "rule": "nodes joined by pointers",
        "invariant": [
            "head points at the first node and the last node's next is NULL, which is how "
            "every loop knows where to stop.",
            "insertAtEnd() walks to the last node and links it, insertAtStart() only moves "
            "head - that difference is worth marks.",
            "remove() keeps a prev pointer so the node before the target can be relinked; "
            "without it the list breaks.",
            "The destructor walks the list and deletes every node, so the program does not "
            "leak memory - markers often look for exactly this.",
        ],
        "delete": [
            "Do not use std::list, std::vector or new[] arrays of nodes.",
            "Do not forget delete on the removed node - it is a memory leak and an easy "
            "mark to lose.",
            "Do not print inside the class only; the question asks for a display() method "
            "and a main() that shows the result.",
        ],
        "mistakes": [
            "losing head when inserting at the start",
            "not handling the empty list in remove()/display()",
            "walking with current = current->next before using current",
            "returning a bool from remove() but printing nothing when the value is absent",
        ],
        "viva": "A singly linked list stores each value in a node with a next pointer. "
                "head is the only entry point, insertion at the start is O(1), insertion at "
                "the end and deletion are O(n) because the list has to be walked. remove() "
                "relinks prev to current->next and deletes current.",
    },
    "bst": {
        "name": "binary search tree",
        "rule": "left subtree smaller, right subtree larger",
        "invariant": [
            "Every node keeps the ordering rule: everything in the left subtree is "
            "smaller, everything in the right subtree is larger - that is what makes "
            "search O(height) instead of O(n).",
            "insert() and search() are recursive and both return at the NULL child, which "
            "is where a new node goes and where a failed search ends.",
            "inorder() visits left, node, right, so its output is sorted - the cheapest "
            "proof that the tree is a valid BST.",
        ],
        "delete": [
            "Do not mix AVL rotations into a BST answer - the question asked for a BST, "
            "and extra balancing code costs presentation marks and can break the build.",
            "Do not use std::map or std::set.",
            "Do not store the tree in an array unless the question says so.",
        ],
        "optional": {
            "delete": "Deletion has three cases (leaf, one child, two children); the "
                      "two-child case replaces the value with the smallest node of the "
                      "right subtree, so the ordering rule survives.",
        },
        "mistakes": [
            "comparing with <= on both sides, which sends equal values to the left and "
            "breaks the ordering rule",
            "printing nodes without spaces, so the traversal cannot be read",
            "deleting a two-child node by simply freeing it, which orphans a subtree",
            "searching with a loop that never moves to the correct child",
        ],
        "viva": "A BST is a binary tree where every left descendant is smaller and every "
                "right descendant is larger than its node. Insert and search follow that "
                "rule down one path, so they cost the height of the tree. Inorder traversal "
                "prints the values in sorted order, which is the standard way to prove the "
                "tree is correct.",
    },
}


# ---------------------------------------------------------------------------
# what this particular question adds on top of the template
# ---------------------------------------------------------------------------

SCENARIO_CUES = [
    (r'\bmenu\b|menu\s*-\s*driven',
     "The question mentions a menu, so main() needs a loop (do { switch } while) that keeps "
     "asking until the user quits. The class itself does not change."),
    (r'do\s+not\s+use\s+(any\s+)?(stl|library|built[-\s]?in)|without\s+(using\s+)?(stl|library)',
     "It forbids libraries: keep the array or the nodes and write every operation by hand - "
     "no <stack>, <queue>, <vector> or <list>."),
    (r'\btemplate\b|\bgeneric\b',
     "It asks for a template, so put template <class T> above the class and replace int with T "
     "in the data member and in the parameters; main() then instantiates it with <int>."),
    (r'\brecursi',
     "It asks for recursion: the operation must call itself on the smaller part and you must "
     "state the base case in a comment - that comment is usually a mark."),
    (r'\b(time|space)\s+complexity\b|big[\s-]?o|\bO\(n\)',
     "It asks for complexity: add one comment per operation - O(1) for stack push/pop and queue "
     "enqueue/dequeue, O(n) for list search, O(height) for a BST."),
    (r'\bfile\b|\bread\s+from\b|\bwrite\s+to\b|\btxt\b',
     "It mentions a file, so add an ifstream/ofstream block inside main() that reads the values "
     "and then inserts them into the same structure; keep a fallback so the program still runs "
     "when the file is missing."),
    (r'\buser\s+(input|enter)|from\s+the\s+keyboard|\bcin\b|\binput\b',
     "It says the values are typed by the user: replace the sample values in main() with cin, "
     "but keep one printed line so the marker still sees the output."),
    (r'\bundo\b|\bback\b|previous\s+page|\bhistory\b|\breverse\b',
     "This is the undo / back / reverse scenario. The stack is chosen because the newest item "
     "must come out first - write that sentence in the answer, it is often its own mark."),
    (r'\bprinter\b|\bticket\b|\bwaiting\b|\bline\s+of\s+people\b|\bserver\b|\bjob\b',
     "This is the queue scenario: first come, first served. The oldest request is handled first, "
     "which is exactly what dequeue does - say that, and show the order in the output."),
    (r'\bstudent|\bemployee|\brecord|\bbook\b|\bproduct\b',
     "It stores records rather than plain numbers: add a struct with the fields the question "
     "names, keep the same structure, and store the struct instead of int."),
    (r'\bascending|\bsorted|\bin\s+order\b',
     "It asks for sorted output: do not call a library sort - use the traversal (inorder for a "
     "BST) or insert in the right position."),
    (r'\bdelete\b|\bremove\b',
     "Deletion is asked for: handle the empty structure and the value-not-found case explicitly "
     "and print a line for each, otherwise those marks are lost."),
    (r'\bcount\b|\bsize\b|\bnumber\s+of\b|\btotal\b',
     "It asks for a count or a total: keep one int member and update it in the same place the "
     "structure changes, so the two can never disagree."),
    (r'\b(max|maximum|largest|highest)\b|\b(min|minimum|smallest|lowest)\b',
     "It asks for a max/min: add one method that walks the structure and keeps the best value "
     "seen so far, then call it in main() after the data is in."),
    (r'\bsearch\b|\bfind\b|\blocate\b',
     "It asks for a search: report both outcomes - found with its position, and not found with a "
     "printed message; a silent return is the most common lost mark."),
    (r'\binfix\b|\bpostfix\b|\bprefix\b',
     "This is a conversion question. The stack holds operators only: copy operands straight to "
     "the output, pop while the top has higher or equal precedence, and empty the stack at the "
     "end. For a closing bracket, pop until the matching opening bracket."),
    (r'\bevaluat',
     "The evaluation part is separate from the conversion: scan the postfix string, push "
     "numbers, and on an operator pop two values - the second pop is the left operand. Mixing "
     "those two up is the classic mistake."),
    (r'balanced|matching\s+(pair|bracket)|parenthes|bracket',
     "For the balanced check: push every opening bracket, on a closing bracket compare it with "
     "the top and fail if they do not match, and at the end the stack must be empty."),
    (r'palindrome',
     "For a palindrome: push every character, then pop and compare with the original string from "
     "the start; the stack gives you the reverse for free."),
    (r'\bhanoi\b|towers?\s+of',
     "Towers of Hanoi is recursion, not a loop: move n-1 discs to the spare peg, move the last "
     "disc, then move n-1 onto it. The number of moves is 2^n - 1, which is worth one printed "
     "line."),
    (r'\bdecimal\b|\bbinary\b|\boctal\b|\bhex\b|\bbase\b',
     "Base conversion is repeated division: keep the remainders on the stack, then pop them to "
     "print the digits in the right order - that reversal is exactly why a stack is asked for."),
    (r'\bduplicate\b|\bunique\b|\bsame\b',
     "It mentions duplicates: decide the rule out loud in a comment (keep the first, skip the "
     "rest) and follow it in the insert method."),
]


def scenario_notes(question, spec):
    """Advice triggered by the words of this question, not by the template."""
    low = question.lower()
    notes = []
    for pattern, advice in SCENARIO_CUES:
        if re.search(pattern, low):
            notes.append(advice)
    # a capacity written in the question but not in the template's sample data
    numbers = re.findall(r'\b(\d{1,3})\b', question)
    if numbers and spec.get("family") in ("stack", "queue"):
        used = sorted({int(n) for n in numbers if 1 <= int(n) <= 500})[:4]
        if spec.get("capacity") in used:
            used = [n for n in used if n != spec.get("capacity")]
        if used:
            notes.append(
                "The question itself contains the number(s) %s - if one of them is the size, "
                "the constant CAPACITY must be that number, not the 10 used in the sample."
                % ", ".join(str(n) for n in used))
    return notes


def code_outline(code):
    """Method signatures with line numbers - small enough for a 1B model."""
    rows = []
    for number, line in enumerate(code.splitlines(), 1):
        match = re.match(r'\s{4}(?:bool|void|int|Node\*?)\s+(\w+)\s*\(', line)
        if match:
            rows.append("%s() line %d" % (match.group(1), number))
    return "; ".join(rows[:14])

# ---------------------------------------------------------------------------
# the notes themselves
# ---------------------------------------------------------------------------

def _what_it_does(spec, code):
    family = spec["family"]
    cls = spec["class"]
    lines = []
    head = line_of(code, r'\bclass\s+%s\b' % re.escape(cls))
    main_line = line_of(code, r'\bint\s+main\s*\(')
    lines.append(
        "The question asked for one structure only, so the answer is one class, %s, "
        "declared at %s, with main() at %s. Everything the marker can see is inside "
        "those two blocks." % (cls, _at(head), _at(main_line)))

    wanted = []
    for operation in ("push", "pop", "peek", "enqueue", "dequeue", "insert",
                      "insertAtStart", "insertAtEnd", "remove", "delete",
                      "search", "inorder", "preorder", "postorder", "height",
                      "isEmpty", "isFull", "display"):
        start, end = line_range_of(code, r'\b\w+\s+%s\s*\(' % operation)
        if start:
            wanted.append("%s() at lines %d-%d" % (operation, start, end))
    if wanted:
        lines.append("The class implements exactly these methods: " + "; ".join(wanted) +
                     ".")
    return "\n\n".join(lines)


def _why_correct(spec):
    text = FAMILY_TEXT.get(spec["family"])
    if not text:
        return ""
    bullets_list = list(text["invariant"])
    for trigger, sentence in (text.get("optional") or {}).items():
        if trigger in (spec.get("ops") or []):
            bullets_list.append(sentence)
    bullets = "\n".join("  - " + item for item in bullets_list)
    return ("Why this answer is correct, in the marker's language:\n" + bullets)


def _scenario_changes(spec, code):
    """Concrete edits: 'if the question says X, change line N'."""
    family = spec["family"]
    cls = spec["class"]
    class_line = line_of(code, r'\bclass\s+%s\b' % re.escape(cls))
    cap_line = line_of(code, r'CAPACITY\s*=')
    top_line = line_of(code, r'\b%s\s*=\s*-1' % re.escape(spec["names"]["top"]))
    changes = []

    if family in ("stack", "queue"):
        changes.append(
            "Different capacity (say 5 instead of %d): change the constant on %s and "
            "nothing else - every bound in the program is written in terms of CAPACITY."
            % (spec["capacity"], _at(cap_line)))
    if family == "stack" and spec["storage"] == "array":
        changes.append(
            "Different class name: rename it on %s and on the constructor - the marker "
            "checks the name against the question." % _at(class_line))
        if top_line:
            changes.append(
                "Question asks for topIndex instead of top: rename the variable on %s "
                "and in every method that uses it (push, pop, peek, isEmpty, isFull)."
                % _at(top_line))
    if family == "stack" and spec["storage"] == "linked":
        changes.append(
            "Question says array instead of linked nodes: replace the Node pointer with "
            "int data[CAPACITY] and keep the same method names - the checks in this "
            "answer are written per method, so the shape does not matter to the marker.")
    if family == "queue":
        changes.append(
            "Question asks for a linear queue instead of circular: keep front and rear, "
            "but advance them with ++ instead of (x + 1) % CAPACITY, and add a shift or "
            "a 'queue is full when rear == CAPACITY - 1' rule.")
    if family == "list":
        changes.append(
            "Question asks for insert at a position or delete by position: add an index "
            "parameter and walk with a counter until the counter reaches it.")
    if family == "bst":
        if "delete" not in (spec.get("ops") or []):
            changes.append(
                "Question adds 'delete a node': the three deletion cases must be written "
                "out (leaf, one child, two children with the inorder successor).")
        else:
            changes.append(
                "The delete code is already here: the three cases are leaf, one child, and "
                "two children (replaced by the smallest node of the right subtree). If the "
                "marker asks what happens when the value is absent, the program prints a "
                "'not found' line instead of crashing.")
        changes.append(
            "Question says AVL or balanced: that is a different answer - rotations "
            "(LL, RR, LR, RL) and a balance factor are required, so do not submit this "
            "file for an AVL question.")
    changes.append(
        "The question adds an operation (size, count, reverse, print in reverse): add one "
        "method inside %s and one call in main(); do not rewrite the class." % cls)
    return "If the question changes, here is exactly what to edit:\n" + \
        "\n".join("  %d. %s" % (n, item) for n, item in enumerate(changes, 1))


def _what_to_delete(spec):
    text = FAMILY_TEXT.get(spec["family"], {})
    items = list(text.get("delete", []))
    items.append("Do not rename anything the question named - the class, the capacity "
                 "and the index variables are all checked literally.")
    items.append("Do not paste a whole reference program with several topics in it; a "
                 "second class or an unasked algorithm reads as not answering the question.")
    return "What to delete, and what never to write:\n" + \
        "\n".join("  x " + item for item in items)


def _marks(spec, checks):
    passed = sum(1 for _, ok, _ in checks if ok)
    rows = []
    for name, ok, note in checks:
        rows.append("  [%s] %s%s" % ("PASS" if ok else "TODO", name,
                                     ("  (" + note + ")") if note and not ok else ""))
    head = ("How the marks are earned for THIS question: %d of %d requirement checks "
            "pass. Each line below is one thing the marker can tick." % (passed, len(checks)))
    tail = ("The same list is what to check in the exam if you have to type the program "
            "by hand: one class, the asked names, the asked capacity, the asked "
            "operations, printed error cases, and a main() that demonstrates them.")
    return head + "\n" + "\n".join(rows) + "\n\n" + tail


def _mistakes(spec):
    text = FAMILY_TEXT.get(spec["family"], {})
    items = text.get("mistakes", [])
    return "The mistakes that cost marks on this exact question:\n" + \
        "\n".join("  %d. %s" % (n, item) for n, item in enumerate(items, 1))


def _viva(spec):
    text = FAMILY_TEXT.get(spec["family"], {})
    if not text:
        return ""
    return ("If you have to explain it out loud (viva / lab check), say this:\n  \"" +
            text["viva"] + "\"")


def fact_sheet(question, spec, checks, code):
    """The compact, verified facts. This is the only thing a model ever sees."""
    failed = [name for name, ok, _ in checks if not ok]
    return (
        "STRUCTURE: %s (%s storage)\n"
        "CLASS: %s\n"
        "CAPACITY: %s\n"
        "OPERATIONS ASKED: %s\n"
        "CHECKS PASSED: %d of %d\n"
        "CHECKS NOT PASSED: %s\n"
        "QUESTION: %s"
    ) % (
        spec.get("family"), spec.get("storage"), spec.get("class"),
        spec.get("capacity"), ", ".join(spec.get("ops") or []) or "core only",
        len(checks) - len(failed), len(checks), ", ".join(failed) or "none",
        " ".join(question.split())[:400])


def build_notes(question, spec, checks, code, answer_name):
    """Full Notepad-ready notes. Deterministic, no model involved."""
    family = spec.get("family")
    title = FAMILY_TEXT.get(family, {}).get("name", family)
    header = (
        "%s\nEXAM NOTES - %s\n%s\n\nQuestion (as typed):\n  %s\n\nAnswer file: %s\n"
        "Structure: %s | class: %s%s\n"
    ) % (RULE, title.upper(), RULE, " ".join(question.split())[:400], answer_name,
         title, spec.get("class"),
         "" if family == "bst" else " | capacity: %s" % spec.get("capacity"))

    parts = [header]
    if family in FAMILY_TEXT:
        parts += [
            "1. WHAT THE ANSWER DOES\n" + _what_it_does(spec, code),
            "2. " + _why_correct(spec).replace("Why this answer is correct, in the "
                                               "marker's language:", "WHY IT IS CORRECT"),
            "3. " + _scenario_changes(spec, code).replace(
                "If the question changes, here is exactly what to edit:",
                "IF THE QUESTION CHANGES (SCENARIOS)"),
            "3b. WHAT YOUR OWN QUESTION ADDS\n" + (
                "\n".join("  - " + item for item in scenario_notes(question, spec))
                if scenario_notes(question, spec) else
                "  Nothing beyond the standard form was detected. Answer the template as it is "
                "and spend the saved time on the output lines in main()."),
            "4. " + _what_to_delete(spec).replace(
                "What to delete, and what never to write:",
                "WHAT TO DELETE / NEVER WRITE"),
            "5. " + _marks(spec, checks).replace(
                "How the marks are earned for THIS question:", "HOW THE MARKS ARE EARNED"),
            "6. " + _mistakes(spec).replace(
                "The mistakes that cost marks on this exact question:",
                "MISTAKES THAT COST MARKS"),
            "7. " + _viva(spec).replace(
                "If you have to explain it out loud (viva / lab check), say this:",
                "SPOKEN ANSWER (20 SECONDS)"),
        ]
    else:
        parts.append(
            "1. WHAT THIS IS\n  The question is not a single-structure task, so the "
            "answer is the verified reference program for this topic. Read it as a "
            "template: the structure and the comments are the parts to memorise.")

    if family in FAMILY_TEXT:
        parts.append(
            "8. IF YOU HAVE TO TYPE IT IN THE EXAM (ORDER OF WRITING)\n"
            "  1. Write the class skeleton with private data and the constructor first "
            "(about 6 lines). A skeleton that compiles is worth more than a perfect method "
            "in a file that does not build.\n"
            "  2. Write the two boundary methods next - isEmpty/isFull (or the NULL test). "
            "Every other method calls them, so this removes half the possible bugs.\n"
            "  3. Write the operations the question names, in the order it names them.\n"
            "  4. Write main() last: three normal calls, then one call that triggers the "
            "error case, and print between them so the output can be read.\n"
            "  5. Compile before adding comments or extra features. A warning-free compile "
            "is usually a separate mark.\n"
            "  6. Time guide: skeleton 2 minutes, boundary methods 2 minutes, operations 5 "
            "minutes, main and the error demo 3 minutes, compile and fix 3 minutes.")

    parts.append(RULE + "\nEND OF NOTES")
    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# notes for a vault reference answer (application / advanced topics)
# ---------------------------------------------------------------------------

def build_reference_notes(question, file_name, code):
    """Notes for the 'use the verified reference program' path."""
    topic = file_name.rsplit(".", 1)[0].replace("_", " ")[:60]
    methods = ", ".join(sorted(set(re.findall(
        r'\b(?:void|int|bool|float|double|long)\s+(\w+)\s*\(', code)))[:10])
    cues = scenario_notes(question, {"family": "none"})
    parts = [
        "%s\nEXAM NOTES - REFERENCE ANSWER\n%s\n\nQuestion (as typed):\n  %s\n\n"
        "Reference file: %s\nTopic: %s\nFunctions found: %s\n"
        % (RULE, RULE, " ".join(question.split())[:400], file_name, topic,
           methods or "see the file"),
        "1. WHAT THIS FILE IS\n  This question is an application or an advanced topic, so the "
        "answer is a complete verified program that already contains the structure and the "
        "algorithm. Read it as a template, not as a sentence to copy blindly: your question "
        "will change the names, the numbers and the output lines.",
        "2. WHAT YOUR OWN QUESTION ADDS\n" + (
            "\n".join("  - " + item for item in cues) if cues else
            "  Nothing beyond the standard form was detected; keep the program as it is and "
            "adjust the sample data to the question."),
        "3. WHAT TO CHANGE BEFORE SUBMITTING\n"
        "  - put the question's own names in: structure name, capacity, the fields it mentions\n"
        "  - replace the sample values in main() with the ones from the question (or with cin)\n"
        "  - make main() print one line per operation, in the order the question lists them\n"
        "  - add one printed line for each error case the question mentions (empty, full, "
        "not found)",
        "4. WHAT TO DELETE / NEVER WRITE\n"
        "  x do not keep parts of this file that answer a different question - a second "
        "unrelated class or an algorithm the marker did not ask for reads as not answering\n"
        "  x do not use STL containers when the question says to implement the structure\n"
        "  x do not leave a function that silently returns on error; print the message",
        "5. HOW THE MARKS COME\n  one mark for the class/structure, one for the operations the "
        "question names, one for correct behaviour on the sample data, one for the printed "
        "output, one for the error cases, one for clean compilation. Check each before you "
        "submit, in that order.",
        "6. SPOKEN ANSWER\n  \"The program implements %s. The structure keeps the values in "
        "the order the question needs, each operation is a separate function, and main() "
        "demonstrates every one of them including the failure case.\"" % topic,
        "7. IF YOU HAVE TO TYPE IT IN THE EXAM\n  write the structure first, then the two "
        "operations the question names, then main() with three calls and one error case. "
        "Compile before adding anything else.",
    ]
    return "\n\n".join(parts) + "\n\n" + RULE + "\nEND OF NOTES"


# ---------------------------------------------------------------------------
# optional model: two paragraphs of scenario advice, guarded
# ---------------------------------------------------------------------------

def find_engine():
    for folder in ("engine", "model", "."):
        base = os.path.join(BASE_DIR, folder)
        if not os.path.isdir(base):
            continue
        for name in ENGINE_NAMES:
            path = os.path.join(base, name)
            if os.path.isfile(path):
                return path
    return None


def find_model():
    for folder in ("model", "engine", "."):
        base = os.path.join(BASE_DIR, folder)
        if not os.path.isdir(base):
            continue
        for name in sorted(os.listdir(base)):
            if name.lower().endswith(".gguf"):
                return os.path.join(base, name)
    return None


BAD_OUTPUT = ("#include", "std::", "```", "{", "}", "<|", "printf(", "struct ",
             "int main", "for (", "while (", "void ", "return ")
VERDICT_WORDS = ("incorrect", "wrong answer", "you failed", "invalid answer",
                 "not correct", "should have been")


def find_grammar():
    path = os.path.join(BASE_DIR, "prose.gbnf")
    return path if os.path.isfile(path) else None


def clean_model_text(text):
    """Keep only the guarded part of a model answer, or None if it is unusable."""
    text = text.strip()
    for marker in ("<|im_end|>", "<|im_start|>", "</s>", "###"):
        text = text.split(marker)[0]
    text = "\n".join(line for line in text.splitlines()
                     if not line.strip().startswith(">"))
    text = re.sub(r"^(assistant|Answer|Summary)\s*[:\-]\s*", "", text.strip(), flags=re.I)
    text = text.strip()
    if not 200 <= len(text) <= 2000:
        return None
    low = text.lower()
    if any(bad in text for bad in BAD_OUTPUT):
        return None
    if any(word in low for word in VERDICT_WORDS):
        return None
    sentences = [part for part in re.split(r"[.!?]\s+", text) if len(part.split()) > 3]
    if len(sentences) < 3:
        return None
    facts = {"stack", "queue", "list", "tree", "array", "class", "capacity", "push",
             "pop", "peek", "empty", "full", "node", "pointer", "index", "marks",
             "answer", "question", "program", "delete", "search", "print", "main",
             "loop", "value", "student", "output", "method"}
    if len(set(re.findall(r"[a-z]+", low)) & facts) < 4:
        return None
    return " ".join(text.split())


def grounded(text, spec):
    """The advice must at least talk about the right class or operations."""
    low = text.lower()
    cls = (spec.get("class") or "").lower()
    ops = [op.lower() for op in (spec.get("ops") or [])]
    if not cls and not ops:
        # reference answers have no parsed class/ops; the domain-word check in
        # clean_model_text already applies
        return True
    if cls and cls in low:
        return True
    return sum(1 for op in ops if op in low) >= 2


def model_size_ok(minimum=400):
    """A model big enough to be worth switching on automatically (400 MB+).

    The 94 MB model that fits inside this package runs, but its advice is not
    trustworthy (it invents details), so it is only used with --ai, where the
    notes label it and the deterministic sections stay the authority.
    """
    model = find_model()
    if not model:
        return False
    try:
        return os.path.getsize(model) >= minimum * 1024 * 1024
    except OSError:
        return False


def _prompt(question, spec, checks, code):
    failed = [name for name, ok, _ in checks if not ok]
    facts = (
        "Structure: %s. Class: %s. Capacity: %s. Operations asked: %s. "
        "Requirement checks passed: %d of %d. Not passed: %s.\n"
        "Methods in the generated program: %s\n"
        "Question: %s"
    ) % (
        spec.get("family"), spec.get("class"), spec.get("capacity"),
        ", ".join(spec.get("ops") or []) or "core only",
        len(checks) - len(failed), len(checks), ", ".join(failed) or "none",
        code_outline(code) or "single class", " ".join(question.split())[:500])
    extra = scenario_notes(question, spec)
    if extra:
        facts += "\nFacts about this question: " + " ".join(extra[:4])
    system = (
        "You are a data structures examiner helping a student who already has a correct "
        "program. Write exactly two short paragraphs of plain English advice. Paragraph one: "
        "what the program already does right for this question. Paragraph two: what the "
        "student must change, add or delete for the scenario in the question, and where. "
        "Never write code. Never use braces, angle brackets or function bodies. Do not "
        "repeat the question. Do not say the answer is wrong. Keep the whole answer under "
        "170 words.")
    return ("<|im_start|>system\n" + system + "<|im_end|>\n<|im_start|>user\n" + facts +
            "<|im_end|>\n<|im_start|>assistant\n")


def ai_advice(question, spec, checks, code, timeout=300):
    """Two paragraphs from a local model, or None.

    The model sees a fact sheet, not the program: it is asked to give scenario
    advice for a correct answer. Anything that looks like code, verdicts, tags
    or a half sentence is rejected and the deterministic notes are kept.
    """
    engine, model = find_engine(), find_model()
    if not engine or not model:
        return None
    command = [engine, "-m", model, "-p", _prompt(question, spec, checks, code),
               "-n", "320", "-c", "4096", "--temp", "0.4", "--repeat-penalty", "1.1",
               "--no-display-prompt"]
    grammar = find_grammar()
    if grammar:
        command += ["--grammar-file", grammar]
    try:
        done = subprocess.run(command, capture_output=True, text=True, timeout=timeout,
                              cwd=BASE_DIR, encoding="utf-8", errors="replace")
    except (OSError, subprocess.SubprocessError):
        return None
    text = clean_model_text(done.stdout or "")
    if text and not grounded(text, spec):
        return None
    return text


def write_notes(question, spec, checks, code, answer_name, out_dir, use_ai=False):
    """Write <out_dir>/exam_notes_<answer>.txt and return (path, used_ai)."""
    notes = build_notes(question, spec, checks, code, answer_name)
    advice = ai_advice(question, spec, checks, code) if use_ai else None
    if advice:
        paragraphs = re.split(r"(?<=[.!?])\s{2,}", advice)
        body = "\n\n".join(paragraphs[:3])
        notes = notes.replace(
            RULE + "\nEND OF NOTES",
            "9. SCENARIO ADVICE FROM THE LOCAL MODEL\n"
            "  (written from the fact sheet above; sections 1-8 are the authority - if this\n"
            "   paragraph disagrees with them, follow them and not this)\n"
            + body + "\n\n" + RULE + "\nEND OF NOTES")
    path = os.path.join(out_dir, "exam_notes_" + answer_name.replace(".cpp", "") + ".txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(notes + "\n")
    return path, bool(advice)


def write_reference_notes(question, file_name, code, out_dir, use_ai=False):
    """Notes for the reference-program path, same file naming as the answer path."""
    notes = build_reference_notes(question, file_name, code)
    if use_ai:
        pseudo = {"family": "none", "class": "", "ops": [], "capacity": "",
                  "storage": ""}
        advice = ai_advice(question, pseudo, [], code)
        if advice:
            paragraphs = re.split(r"(?<=[.!?])\s{2,}", advice)
            notes = notes.replace(
                RULE + "\nEND OF NOTES",
                "8. SCENARIO ADVICE FROM THE LOCAL MODEL\n"
                "  (written from the question and the topic; sections 1-7 are the "
                "authority)\n" + "\n\n".join(paragraphs[:3]) + "\n\n" + RULE +
                "\nEND OF NOTES")
    title = re.sub(r"[^A-Za-z0-9]+", "_", file_name.rsplit(".", 1)[0])[:40]
    path = os.path.join(out_dir, "exam_notes_reference_%s.txt" % title)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(notes + "\n")
    return path
