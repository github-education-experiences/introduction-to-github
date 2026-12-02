"""Question-specific notes.

The old notes were a per-family essay: the same paragraphs for every stack
question.  This module writes the opposite: it compares the question that was
actually pasted with the answer file that was actually produced and prints only
the differences, with line numbers and the exact text to replace.

Everything here is a rule over the two texts - question and code - so every
sentence is a fact that can be checked against the file.  When there is nothing
to change, the note says so and does not invent work.
"""

import os
import re

RULE = "=" * 70
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LIBRARY_DIR = os.path.join(BASE_DIR, "library", "cpp")

STOP = set("""write a an the program programs code c cpp c++ using use class classes
implement implementation complete full question paper lab task assignment in of
for with and or to from that this it its your own all every also must should
please create make give me my can you need required requirements following
data structure structures application system needs need called named name
function functions method methods member methods operation operations include
includes included demonstrate show output inputs input values value number numbers
integer ints array arrays size maximum max minimum min capacity hold holds store
stores able such as if then else while return void main""".split())

# canonical operation -> (question phrasings, method names that implement it)
OPS = [
    ("push", r"\bpush(?:ing|ed)?\b", r"^(push)$"),
    ("pop", r"\bpop(?:ping|ped)?\b", r"^(pop)$"),
    ("peek", r"\b(peek|top element|view the top)\b", r"^(peek|top|getTop)$"),
    ("enqueue", r"\benqueue|\benque\b|\binsert into (?:the )?queue", r"^(enqueue|add)$"),
    ("dequeue", r"\bdequeue|\bdeque\b|\bremove from (?:the )?queue", r"^(dequeue|remove)$"),
    ("front", r"\bfront\b|\bfront element\b", r"^(front|getFront|peek|top|frontValue)$"),
    ("rear", r"\brear\b|\bback element\b", r"^(rear|getRear|back)$"),
    ("isEmpty", r"\bis\s*empty|emptiness|empty check", r"^(isEmpty|empty)$"),
    ("isFull", r"\bis\s*full|full check|overflow", r"^(isFull|full)$"),
    ("display", r"\b(display|print|show|traverse|list all|output the)\b",
     r"^(display|print|show|traverse|printList|displayList)$"),
    ("count", r"\b(count|size|length|number of (?:nodes|elements))\b",
     r"^(count|size|length|getCount|getSize|countNodes)$"),
    ("insertFront", r"\b(insert|add|push)\w*\s+(?:at\s+)?(?:the\s+)?(?:front|beginning|head|start)\b"
                    r"|\binsertAtHead\b|\binsertFront\b",
     r"^(insertFront|insertAtHead|insertAtFront|pushFront|addFront|insertBegin)$"),
    ("insertEnd", r"\b(insert|add|push)\w*\s+(?:at\s+)?(?:the\s+)?(?:end|back|tail|last)\b"
                  r"|\binsertEnd\b|\bappend\b",
     r"^(insertEnd|insertAtEnd|insertAtTail|insertBack|append|pushBack|addEnd)$"),
    ("deleteFront", r"\b(delete|remove|pop)\w*\s+(?:from\s+)?(?:the\s+)?(?:front|beginning|head)\b",
     r"^(deleteFront|deleteFromFront|removeFront|popFront|deleteAtHead|deleteBegin)$"),
    ("deleteEnd", r"\b(delete|remove|pop)\w*\s+(?:from\s+)?(?:the\s+)?(?:end|back|tail|last)\b",
     r"^(deleteEnd|deleteFromEnd|removeEnd|popBack|deleteBack|deleteAtTail)$"),
    ("insertAt", r"\b(insert|add)\w*\s+(?:at|on)\s+(?:a\s+)?(?:given\s+|specific\s+|any\s+)?"
                 r"(?:position|index|location|place)\b|\binsertAt\b|\binsert\w*At\w*\b",
     r"^(insertAt|insertAtPosition|insertAtPos|insertPosition)$"),
    ("deleteAt", r"\b(delete|remove)\w*\s+(?:at|from)\s+(?:a\s+)?(?:given\s+|specific\s+|any\s+)?"
                 r"(?:position|index|location)\b|\bdeleteAt\b|\bremoveAt\b",
     r"^(deleteAt|deleteAtPosition|deleteAtPos|removeAt)$"),
    ("deleteValue", r"\b(delete|remove)\w*\s+(?:a\s+)?(?:given\s+|specific\s+|particular\s+)?"
                    r"(?:value|key|node with|element)\b|\bdeleteNode\b|\bdeleteByValue\b",
     r"^(deleteValue|deleteByValue|deleteNode|removeValue|remove|deleteKey|deleteItem)$"),
    ("insert", r"\binsert(?:ing|ion)?\b|\badd (?:a |an |the )?(?:new )?(?:node|element|item|key)\b",
     r"^(insert|insertNode|insertKey|add|addNode|insertValue)$"),
    ("delete", r"\bdelet(?:e|ion)\b|\bremove\b",
     r"^(delete|deleteNode|remove|removeNode|deleteKey|deleteValue)$"),
    ("search", r"\b(search|find|lookup|locate|contains|check (?:if|whether))\b",
     r"^(search|find|contains|lookup|findNode|searchNode|searchKey)$"),
    ("update", r"\b(update|modify|change the value)\b", r"^(update|modify|setValue)$"),
    ("reverse", r"\breverse|\breversal\b|\bin reverse order\b", r"^(reverse|reverseList)$"),
    ("merge", r"\bmerge\b", r"^(merge|mergeLists|concatenate)$"),
    ("sort", r"\bsort(?:ed|ing)?\b", r"^(sort|sortList|bubbleSort)$"),
    ("min", r"\b(minimum|smallest|min value|lowest)\b", r"^(getMin|findMin|minValue|minimum)$"),
    ("max", r"\b(maximum|largest|max value|highest)\b", r"^(getMax|findMax|maxValue|maximum)$"),
    ("height", r"\bheight\b", r"^(height|getHeight)$"),
    ("inorder", r"\bin-?order\b", r"^(inorder|inOrder|inorderTraversal)$"),
    ("preorder", r"\bpre-?order\b", r"^(preorder|preOrder)$"),
    ("postorder", r"\bpost-?order\b", r"^(postorder|postOrder)$"),
    ("rotations", r"\brotations?\b|\bll\b.*\brr\b|\blr\b.*\brl\b",
     r"^(rotateLeft|rotateRight|leftRotate|rightRotate)$"),
    ("rotateLeft", r"\b(left rotation|rotate left|LL rotation)\b", r"^(rotateLeft|leftRotate)$"),
    ("rotateRight", r"\b(right rotation|rotate right|RR rotation)\b", r"^(rotateRight|rightRotate)$"),
    ("heapify", r"\bheapify\b", r"^(heapify|buildHeap|siftDown|siftUp)$"),
    ("extractTop", r"\b(extract|delete (?:the )?(?:min|max|root)|remove (?:the )?(?:min|max))\b",
     r"^(extractMin|extractMax|extractTop|deleteMin|deleteMax|removeTop)$"),
    ("hashFunction", r"\bhash function\b", r"^(hash|hashOf|hashFunction|hashKey)$"),
    ("bfs", r"\b(bfs|breadth first)\b", r"^(bfs|BFS)$"),
    ("dfs", r"\b(dfs|depth first)\b", r"^(dfs|DFS)$"),
]

SYNONYMS = {
    "front": ["peek", "top", "getTop"],
    "peek": ["top", "getTop", "front"],
    "count": ["size", "length", "getSize"],
    "deleteValue": ["remove", "deleteNode", "deleteKey"],
    "search": ["find", "contains", "lookup"],
    "insertAt": ["insert", "insertPosition"],
    "deleteAt": ["removeAt", "deletePosition"],
    "display": ["print", "show", "traverse"],
    "extractTop": ["extractMin", "extractMax", "deleteRoot"],
    "heapify": ["buildHeap", "siftDown", "siftUp"],
}


DECL = re.compile(
    r"^\s{2,}(?:void|int|bool|string|float|double|char|long|unsigned|[A-Za-z_]\w*\s*\*?)"
    r"\s+([A-Za-z_]\w*)\s*\(([^;{)]*)\)\s*(?:const\s*)?\{?\s*$")


# ---------------------------------------------------------------------------
# question side
# ---------------------------------------------------------------------------

def _flat(text):
    return " ".join(text.split())


def question_facts(question):
    low = question.lower()
    facts = {"class": None, "capacity": None, "type": None, "ops": [],
             "numbers": [], "scenario": []}

    match = re.search(r"\bclass\s+([A-Za-z_]\w*)", question, re.I)
    if not match:
        match = re.search(r"\b(?:called|named)\s+([A-Za-z_]\w*)", question, re.I)
    if match:
        facts["class"] = match.group(1)

    capacity = None
    for pattern in (r"(?:capacity|size|maximum|max|holds|holding|stores)\s*(?:of|=|:)?\s*(\d{1,4})",
                    r"(?:array|stack|queue|list|table)\s+of\s+(?:size\s+)?(\d{1,4})",
                    r"(\d{1,4})\s*(?:elements|items|nodes|students|patients|records|seats|"
                    r"slots|employees|books|cars|marks|roll\s*numbers?|keys?|entries|"
                    r"accounts|subjects|words|prices|tickets|passengers|vehicles|"
                    r"deliveries|numbers)\b"):
        match = re.search(pattern, low)
        if match:
            capacity = int(match.group(1))
            break
    facts["capacity"] = capacity

    if re.search(r"\bstring\b|\bname\b|\bword\b", low):
        facts["type"] = "string"
    elif re.search(r"\bfloat\b|\bdouble\b|\bdecimal\b", low):
        facts["type"] = "float"
    elif re.search(r"\bchar\b|\bletter\b", low):
        facts["type"] = "char"

    ops = []
    for canonical, cue, _names in OPS:
        if re.search(cue, low, re.I) and canonical not in ops:
            ops.append(canonical)
    facts["ops"] = ops

    numbers = []
    for match in re.finditer(r"\b(\d{1,4})\b", question):
        value = int(match.group(1))
        if value == capacity or value < 2 or value > 9999:
            continue
        if value in (8085, 8086, 8088, 80186, 80286, 80386, 80486):
            continue
        if value in numbers:
            continue
        numbers.append(value)
    facts["numbers"] = numbers[:8]

    nouns = [word for word in re.findall(r"[a-z]{4,}", low)
             if word not in STOP and word not in OPS]
    seen = []
    for word in nouns:
        if word not in seen:
            seen.append(word)
    facts["scenario"] = seen[:6]
    return facts


# ---------------------------------------------------------------------------
# code side
# ---------------------------------------------------------------------------

def code_facts(code):
    lines = code.splitlines()
    facts = {"class": None, "capacity_name": None, "capacity": None,
             "type": None, "methods": [], "numbers": [], "classes": [], "params": {}}

    for index, line in enumerate(lines, 1):
        match = re.match(r"class\s+([A-Za-z_]\w*)\s*[:{]", line)
        if match and not match.group(1).lower().endswith("node"):
            facts["classes"].append((match.group(1), index))
    # The main class is the one that owns the most methods; a helper class
    # (Node, ...Node) never wins when a real container class is present.
    best_name, best_count = None, -1
    for name, line in facts["classes"]:
        block = class_body(lines, line)
        count = sum(1 for row in block.splitlines() if DECL.match(row))
        if count > best_count:
            best_name, best_count = name, count
    facts["class"] = best_name

    match = re.search(r"const\s+int\s+(\w+)\s*=\s*(\d+)\s*;", code)
    if match:
        facts["capacity_name"] = match.group(1)
        facts["capacity"] = int(match.group(2))

    for line in lines:
        match = re.match(r"\s{2,}(int|string|float|double|char)\s+\w+\[", line)
        if match:
            facts["type"] = match.group(1)
            break

    for index, line in enumerate(lines, 1):
        match = DECL.match(line)
        if match:
            name = match.group(1)
            if name in ("main", "if", "for", "while", "switch", "return"):
                continue
            if name not in [item[0] for item in facts["methods"]]:
                facts["methods"].append((name, index))
                facts["params"][name] = match.group(2).strip()

    in_main = False
    for line in lines:
        if re.search(r"^int\s+main\s*\(", line):
            in_main = True
        if in_main:
            for value in re.findall(r"\(\s*(\d{1,4})\s*\)|=\s*(\d{1,4})\b", line):
                number = int(value[0] or value[1])
                if number not in facts["numbers"]:
                    facts["numbers"].append(number)
    return facts


def class_body(lines, start):
    """The lines of one class, from its declaration to its closing brace."""
    depth = 0
    began = False
    body = []
    for index in range(start - 1, len(lines)):
        body.append(lines[index])
        depth += lines[index].count("{") - lines[index].count("}")
        if "{" in lines[index]:
            began = True
        if began and depth <= 0:
            break
    return "\n".join(body)


def structure_of(code):
    """Which container the code actually builds, read from its own members."""
    low = code.lower()
    if re.search(r"\bnode\s*\*", low) or "struct node" in low:
        return "list"
    if "front" in low and "rear" in low:
        return "queue"
    if re.search(r"\btop\b", low) and "[" in code:
        return "stack"
    if "left" in low and "right" in low:
        return "bst"
    return ""


def implementing_method(op, code, methods, params=None):
    """The method that implements an operation, best candidate first.

    The best candidate is the one a student can actually call: the exact name
    the question uses, then a public method (no Node* parameter), then the one
    with the shortest parameter list.  A private helper such as
    deleteNode(Node*, int) must never be offered as "this file's delete".
    """
    params = params or {}
    for canonical, _cue, names in OPS:
        if canonical != op:
            continue
        candidates = []
        for name, line in methods:
            if name.lower() == op.lower():
                rank = 0
            elif re.match(names, name):
                rank = 1
            else:
                continue
            arguments = params.get(name, "")
            if re.search(r"\b\w+Node\s*\*|\bNode\s*\*", arguments):
                rank += 10
            candidates.append((rank, len(arguments), name, line))
        if candidates:
            candidates.sort()
            return candidates[0][2], candidates[0][3]
    return None, 0


def arguments_of(params):
    """Argument names from a parameter list, for a one-line wrapper."""
    if not params or params.strip() in ("", "void"):
        return ""
    names = []
    for part in params.split(","):
        piece = part.strip().replace("*", " ").split()
        if len(piece) >= 2:
            names.append(piece[-1].strip("[]"))
    return ", ".join(names)


def wrapper_code(op, name, params, value_type):
    args = arguments_of(params)
    returns = value_type if op in ("front", "peek", "min", "max") else \
        "bool" if op in ("search", "isEmpty", "isFull") else "void"
    return "%s %s(%s) { %s%s(%s); }" % (
        returns, op, params, "" if returns == "void" else "return ", name, args)


def method_block(code, name):
    """(start, end, text) of a method definition inside a class, or None."""
    lines = code.splitlines()
    pattern = re.compile(r"\b%s\s*\([^;]*\)\s*(?:const\s*)?\{" % re.escape(name))
    for index, line in enumerate(lines):
        if pattern.search(line):
            depth = 0
            for cursor in range(index, len(lines)):
                depth += lines[cursor].count("{") - lines[cursor].count("}")
                if depth <= 0 and cursor > index:
                    return index + 1, cursor + 1, "\n".join(lines[index:cursor + 1])
                if depth <= 0 and cursor == index:
                    return index + 1, index + 1, lines[index]
    return None


def method_from_vault(op, family="", value_type="", skip_name=None):
    """A real method for an operation, only from the same structure and type.

    A queue must never receive a stack's display() or a string queue's front():
    the snippet has to compile against the data members it is pasted next to.
    """
    for canonical, _cue, names in OPS:
        if canonical != op:
            continue
        if not os.path.isdir(LIBRARY_DIR):
            return None
        for file_name in sorted(os.listdir(LIBRARY_DIR)):
            if not file_name.endswith(".cpp"):
                continue
            if family and ("_%s_" % family) not in file_name:
                continue
            try:
                text = open(os.path.join(LIBRARY_DIR, file_name), "r",
                            encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            facts = code_facts(text)
            if value_type and facts["type"] and facts["type"] != value_type:
                continue
            for name, _line in facts["methods"]:
                if re.match(names, name) and name != skip_name:
                    block = method_block(text, name)
                    if block and block[2].count("\n") >= 2:
                        return file_name, name, block
    return None


# ---------------------------------------------------------------------------
# notes
# ---------------------------------------------------------------------------

def _quoted(line_text):
    return " ".join(line_text.split())


def _line_text(lines, number):
    if 1 <= number <= len(lines):
        return _quoted(lines[number - 1])
    return ""


def build_notes(question, code, answer_name, source=""):
    """The whole note: question against code, differences only."""
    if answer_name.lower().endswith(".asm"):
        return build_asm_notes(question, code, answer_name, source)
    if re.search(r"difference\s+between|\bcompar\w*\b|\bversus\b|\bvs\.?\b|"
                 r"advantages?|disadvantages?", question, re.I) and \
            not re.search(r"\bwrite (?:a |the )?(?:complete )?(?:c\+\+|program|code)", question, re.I):
        return build_theory_notes(question, code, answer_name, source)
    lines = code.splitlines()
    asked = question_facts(question)
    found = code_facts(code)
    body = []

    head = (
        "%s\nWHAT TO CHANGE IN THIS FILE\n%s\n"
        "Question (as typed):\n  %s\n\nAnswer file: %s  (%d lines)\n"
        % (RULE, RULE, _flat(question)[:500], answer_name, len(lines))
    )
    body.append(head)

    changes = []
    matches = []

    # --- class name -------------------------------------------------------
    asked_class = asked["class"]
    code_class = found["class"]
    if asked_class and code_class:
        if asked_class == code_class:
            matches.append("class name: the file already uses `%s` (line %d) - nothing to rename."
                           % (code_class, _line_of_class(lines, code_class)))
        else:
            hits = [number for number, line in enumerate(lines, 1)
                    if re.search(r"\b%s\b" % re.escape(code_class), line)]
            changes.append(
                "CLASS NAME\n"
                "  your question : %s\n"
                "  this file     : %s\n"
                "  change line %d:  %s\n"
                "              to:  %s\n"
                "%s"
                % (asked_class, code_class, hits[0], _line_text(lines, hits[0]),
                   _line_text(lines, hits[0]).replace(code_class, asked_class),
                   "  also replace it on lines: %s\n"
                   % ", ".join(str(number) for number in hits[1:8])
                   if len(hits) > 1 else ""))

    # --- capacity ---------------------------------------------------------
    asked_cap = asked["capacity"]
    code_cap = found["capacity"]
    if asked_cap:
        if code_cap is None:
            kind = {"list": "list", "bst": "tree", "avl": "tree", "graph": "graph"}.get(
                structure_of(code), "structure")
            matches.append(
                "capacity: the question says %d, but this %s creates one node per item, so "
                "there is no fixed array size to change. Keep the number as the amount of "
                "data you insert in main() so the output matches the question." % (asked_cap, kind))
        elif asked_cap != code_cap:
            number = _line_of(lines, r"const\s+int\s+%s\s*=" % re.escape(found["capacity_name"] or "CAPACITY"))
            changes.append(
                "CAPACITY\n"
                "  your question : %d\n"
                "  this file     : %s = %d (line %d)\n"
                "  change line %d:  %s\n"
                "              to:  %s\n"
                % (asked_cap, found["capacity_name"], code_cap, number, number,
                   _line_text(lines, number),
                   _line_text(lines, number).replace(str(code_cap), str(asked_cap), 1)))
        else:
            matches.append("capacity: the file already uses %d (line %d) - nothing to change."
                           % (code_cap, _line_of(lines, r"const\s+int\s+\w+\s*=")))

    # --- data type --------------------------------------------------------
    asked_type = asked["type"]
    code_type = found["type"]
    if asked_type and code_type and asked_type != code_type:
        hits = [number for number, line in enumerate(lines, 1)
                if re.search(r"\b%s\b" % re.escape(code_type), line)]
        changes.append(
            "DATA TYPE\n"
            "  your question : %s\n"
            "  this file     : %s\n"
            "  replace %s with %s on lines %s\n"
            "  (add  #include <string>  under <iostream> if you switch to string)\n"
            % (asked_type, code_type, code_type, asked_type,
               ", ".join(str(number) for number in hits[:10])))
    elif asked_type and asked_type == code_type:
        matches.append("data type: already %s - nothing to change." % code_type)

    # --- operations -------------------------------------------------------
    requested = [op for op in asked["ops"] if op != "rotations"]
    rotation_note = ""
    if "rotations" in asked["ops"]:
        left = next((line for name, line in found["methods"]
                     if re.match(r"^(rotateLeft|leftRotate)$", name)), 0)
        right = next((line for name, line in found["methods"]
                      if re.match(r"^(rotateRight|rightRotate)$", name)), 0)
        if left and right:
            rotation_note = ("rotations: both rotateLeft() line %d and rotateRight() line %d "
                             "are implemented, so the LL, RR, LR and RL cases are covered."
                             % (left, right))
        else:
            rotation_note = ("rotations: this file is missing one of the two rotations - add "
                             "rotateLeft() and rotateRight() before the insert/delete code that "
                             "calls them.")
    if rotation_note:
        matches.append(rotation_note)

    present, renamed, missing = [], [], []
    for op in requested:
        name, line = implementing_method(op, code, found["methods"], found["params"])
        if not name:
            missing.append(op)
        elif name.lower() == op.lower():
            present.append((op, name, line))
        else:
            renamed.append((op, name, line))

    # One real method can answer several words: insertAt() already covers a
    # plain "insert", deleteAt() covers "delete", and so on.
    covered = {item[0] for item in present + renamed}
    if any(op in covered for op in ("insertAt", "insertFront", "insertEnd")):
        missing = [op for op in missing if op != "insert"]
    if any(op in covered for op in ("deleteAt", "deleteValue", "deleteFront", "deleteEnd")):
        missing = [op for op in missing if op != "delete"]

    if requested:
        if present:
            matches.append(
                "already implemented under the SAME name your question uses: "
                + ", ".join("%s() line %d" % (name, line) for _op, name, line in present) + ".")
        if renamed:
            block = []
            for op, name, line in renamed:
                params = found["params"].get(name, "")
                block.append(
                    "  %s - this file calls it %s() (line %d).\n"
                    "      Either rename it (line %d and every call in main()), or add this "
                    "one line under it:\n\n          %s\n"
                    % (op, name, line, line,
                       wrapper_code(op, name, params, found["type"] or "int")))
            changes.append("THE QUESTION USES A DIFFERENT NAME\n" + "\n".join(block))
        if missing:
            block = []
            family = structure_of(code)
            value_type = found["type"] or "int"
            for op in missing:
                similar = None
                for guess in SYNONYMS.get(op, []):
                    for name, line in found["methods"]:
                        if name.lower() == guess.lower():
                            similar = (name, line)
                            break
                    if similar:
                        break
                if similar:
                    name, line = similar
                    block.append(
                        "  %s - this file does the same job as `%s()` at line %d.\n"
                        "      add this one line under it:\n\n          %s\n"
                        % (op, name, line,
                           wrapper_code(op, name, found["params"].get(name, ""), value_type)))
                    continue
                hint = method_from_vault(op, family, value_type, skip_name=found["class"])
                if not hint:
                    block.append(
                        "  %s - not in this file and not in the vault. Write it next to the "
                        "method that already does the closest thing: same full/empty check "
                        "first, same printing, then update the count field." % op)
                    continue
                file_name, name, (start, end, text) = hint
                block.append(
                    "  %s - not in this file. Paste this method inside `public:` "
                    "(taken from %s, lines %d-%d, same structure and type):\n\n%s\n"
                    % (op, file_name, start, end,
                       "\n".join("        " + row for row in text.splitlines())))
            changes.append("OPERATIONS THE QUESTION ASKS THAT THIS FILE DOES NOT HAVE\n"
                           + "\n".join(block))
    else:
        matches.append("operations: the question does not name individual operations, so the "
                       "file's own set is what you demonstrate in main().")

    # --- sample data ------------------------------------------------------
    asked_numbers = [number for number in asked["numbers"] if number != asked_cap]
    if asked_numbers and found["numbers"]:
        used = found["numbers"][:4]
        if asked_numbers[:4] != used:
            first_calls = [number for number, line in enumerate(lines, 1)
                           if re.search(r"\.\w+\(\s*\d", line)][:3]
            changes.append(
                "SAMPLE DATA IN main()\n"
                "  this file inserts : %s\n"
                "  your question uses: %s\n"
                "  replace the values in main() starting at line %d, then update the "
                "expected output lines under them.\n"
                % (", ".join(str(value) for value in used),
                   ", ".join(str(value) for value in asked_numbers[:4]),
                   first_calls[0] if first_calls else 1))

    # --- section 1 --------------------------------------------------------
    if changes:
        body.append("1. WHAT TO CHANGE (and nothing else)\n\n" + "\n".join(changes))
    else:
        body.append("1. WHAT TO CHANGE\n  Nothing. This file already uses the class name, the "
                    "capacity and the data the question gives; open it, read main(), and use it.\n")

    # --- section 2 --------------------------------------------------------
    if matches:
        body.append("2. ALREADY CORRECT IN THIS FILE\n"
                    + "\n".join("  - " + item for item in matches))

    # --- section 3 --------------------------------------------------------
    if found["methods"]:
        body.append(
            "3. THE METHODS IN THIS FILE (for the explanation)\n"
            + "\n".join("  %-22s line %d" % (name + "()", line)
                        for name, line in found["methods"][:16]))

    # --- section 4 --------------------------------------------------------
    guards = []
    for label, pattern in (("full", r"isFull|is_full|==\s*CAPACITY|==\s*SIZE"),
                           ("empty", r"isEmpty|is_empty|==\s*-1|==\s*0\b"),
                           ("not found", r"not found|Not found|not present")):
        number = _line_of(lines, pattern)
        if number:
            guards.append((label, number, _line_text(lines, number)[:64]))
    if guards:
        body.append("4. THE CHECKS THAT EARN THE ERROR POINTS\n"
                    + "\n".join("  %-9s checked at line %d  ->  %s" % item for item in guards))
    else:
        body.append("4. THE CHECKS THAT EARN THE ERROR POINTS\n  This file has no printed "
                    "full/empty/not-found branch. Add one for each case the question mentions, "
                    "before the operation touches the data.")

    # --- section 5 --------------------------------------------------------
    guard_bits = ["%s check at line %d" % (label, number)
                  for label, number, _text in guards]
    speak = ("This is class %s. It %s. The %s, so every operation checks before it "
             "touches the data." %
             (found["class"] or "the asked class",
              "implements " + ", ".join("%s()" % name for name, _line in found["methods"][:6])
              if found["methods"] else "holds the data",
              " and ".join(guard_bits) if guard_bits else "boundary checks are at the top of each method"))
    body.append("5. HOW TO EXPLAIN IT (20 seconds)\n  \"" + speak + "\"")

    # --- section 6 --------------------------------------------------------
    typed = []
    if found["capacity"]:
        typed.append("const int %s = %d;" % (found["capacity_name"], found["capacity"]))
    typed.append("the class with its private data and constructor")
    if found["methods"]:
        typed.append("the %d methods in this order: %s"
                     % (len(found["methods"]),
                        ", ".join(name for name, _line in found["methods"][:8])))
    typed.append("main(): three normal calls, then one call that prints the error case")
    body.append("6. IF YOU HAVE TO TYPE IT BY HAND\n"
                + "\n".join("  %d. %s" % (index, item) for index, item in enumerate(typed, 1)))

    body.append(RULE + "\nEND OF NOTES")
    return "\n\n".join(body) + "\n"


# ---------------------------------------------------------------------------
# assembly answers
# ---------------------------------------------------------------------------

ASM_VARS = re.compile(r"^\s*([A-Za-z_][\w]*)\s+(db|dw|dd|equ)\s+(.+)$", re.I)


def build_asm_notes(question, code, answer_name, source=""):
    """Notes for an 8086 answer: numbers, messages, procedures - no C++ talk."""
    lines = code.splitlines()
    variables, procedures, messages, calls = [], [], [], []
    for number, raw in enumerate(lines, 1):
        line = raw.split(";", 1)[0]
        match = ASM_VARS.match(line)
        if match and "segment" not in line.lower():
            variables.append((match.group(1), number, match.group(3).strip()[:40]))
        if re.match(r"^\s*[A-Za-z_][\w]*\s+proc\b", line, re.I):
            procedures.append((line.split()[0], number))
        for text in re.findall(r"'([^']{2,})'|\"([^\"]{2,})\"", raw):
            message = text[0] or text[1]
            if message and not message.startswith("$"):
                messages.append((message, number))
        for target in re.findall(r"\bcall\s+([A-Za-z_][\w]*)", line, re.I):
            if target.lower() not in [name.lower() for name in calls]:
                calls.append(target)

    model = _line_of(lines, r"\.model")
    origin = _line_of(lines, r"\borg\s+100h")
    facts = question_facts(question)
    head = ("%s\nWHAT TO CHANGE IN THIS ASSEMBLY FILE\n%s\n"
            "Question (as typed):\n  %s\n\nAnswer file: %s  (%d lines)"
            "%s\n" % (RULE, RULE, _flat(question)[:500], answer_name, len(lines),
                       "\nsource      : " + source if source else ""))

    rows = []
    if messages:
        rows.append("MESSAGES (the text the marker reads on screen)\n"
                    + "\n".join("  line %-4d %s" % (number, message)
                                for message, number in messages[:8])
                    + "\n  put the question's own words here (names, labels, units).")
    if variables:
        rows.append("DATA\n"
                    + "\n".join("  line %-4d %-14s %s" % (number, name, value)
                                for name, number, value in variables[:8])
                    + "\n  change the numbers to the values in your question; keep the sizes.")
    if len(facts["numbers"]) >= 2 and variables:
        rows.append("NUMBERS FROM YOUR QUESTION\n  %s\n  Put them in the data lines "
                    "above so the printed result matches the question."
                    % ", ".join(str(value) for value in facts["numbers"][:6]))

    body = [head]
    body.append("1. WHAT TO CHANGE\n" + ("\n\n".join(rows) if rows else
                "  Nothing structural: open the file and check the messages and the numbers "
                "against the question."))
    if procedures or model or origin:
        body.append("2. HOW THE FILE IS BUILT\n"
                    + ("  line %-4d .model directive\n" % model if model else "")
                    + ("  line %-4d org 100h (COM program)\n" % origin if origin else "")
                    + "\n".join("  line %-4d procedure %s" % (number, name)
                                for name, number in procedures[:8])
                    + ("\n" if procedures else ""))
    if calls:
        body.append("3. THE PROCEDURES IT CALLS\n  " + ", ".join(calls[:10]))
    end = _line_of(lines, r"int\s+21h")
    body.append("4. HOW TO RUN IT\n  Assemble as it is (MASM/TASM in DOSBox), run it, and "
                "paste the screen output under the code%s. The exit interrupt is at line %d."
                % ("", end) if end else
                "4. HOW TO RUN IT\n  Assemble and run it, then paste the screen output "
                "under the code.")
    body.append("5. HOW TO EXPLAIN IT (20 seconds)\n  \"This is an 8086 program: "
                "%s, with the data in the data segment and the work done in %s. It prints through "
                "DOS interrupt 21h and exits with function 4Ch.\""
                % (("procedures " + ", ".join(name for name, _line in procedures[:3]))
                   if procedures else "a single main procedure",
                   (procedures[0][0] if procedures else "the main procedure")))
    body.append(RULE + "\nEND OF NOTES")
    return "\n\n".join(body) + "\n"


# ---------------------------------------------------------------------------
# theory answers
# ---------------------------------------------------------------------------

THEORY = {
    "stack": ("last in, first out", "push/pop at the top only",
              "function calls, undo, bracket matching", "O(1) push and pop"),
    "queue": ("first in, first out", "enqueue at the rear, dequeue at the front",
              "printer jobs, ticket lines, BFS", "O(1) enqueue and dequeue"),
    "list": ("nodes joined by pointers", "insert and delete anywhere by changing links",
             "records that grow and shrink", "O(n) search, O(1) insert at a known node"),
    "bst": ("ordered binary tree", "left is smaller, right is larger",
            "searching a dictionary", "O(log n) when balanced"),
    "avl": ("height balanced BST", "rotations keep the height difference at most 1",
            "indexes that must stay fast", "O(log n) guaranteed"),
    "heap": ("complete binary tree in an array", "parent smaller (or larger) than its children",
             "priority queues, scheduling", "O(log n) insert, O(1) peek"),
    "hash": ("array of buckets", "a hash function turns the key into an index",
             "phone books, caches", "O(1) average search"),
    "graph": ("vertices joined by edges", "stored as a matrix or an adjacency list",
              "maps, networks", "BFS/DFS O(V+E)"),
}


def build_theory_notes(question, code, answer_name, source=""):
    """A comparison question wants words; the file is only the example."""
    found = []
    low = question.lower()
    for key in ("stack", "queue", "list", "bst", "avl", "heap", "hash", "graph"):
        if re.search(r"\b%s" % key, low):
            found.append(key)
    pairs = [THEORY[key] for key in found[:3]]
    head = ("%s\nTHEORY ANSWER NOTES\n%s\n"
            "Question (as typed):\n  %s\n\nExample program saved as: %s%s\n"
            % (RULE, RULE, _flat(question)[:500], answer_name,
               "\n(taken from %s)" % source if source else ""))
    if pairs:
        table = "\n".join("  %-10s %-26s %-42s %s" % (key, order, how, use)
                          for key, (order, how, use, _cost) in zip(found, pairs))
        compare = ("1. THE COMPARISON TO WRITE DOWN\n"
                   "  %-10s %-26s %-42s %s\n" % ("structure", "order", "how it moves", "used for")
                   + table)
    else:
        compare = ("1. THE COMPARISON TO WRITE DOWN\n  Name the structure, its order, how data "
                   "moves in it, one real use, and the cost of its main operations.")
    body = [head, compare,
            "2. THE EXAMPLE TO POINT TO\n  The saved program is the working example of the "
            "structure; quote one method (line numbers follow) instead of pasting the whole "
            "file into a theory answer.",
            "3. WHAT THE MARKER LOOKS FOR\n  one line of definition, one line of difference, "
            "one example each, one line of where each is used. Four sentences beat four paragraphs.",
            RULE + "\nEND OF NOTES"]
    return "\n\n".join(body) + "\n"


def _line_of(lines, pattern):
    for number, line in enumerate(lines, 1):
        if re.search(pattern, line):
            return number
    return 0


def _line_of_class(lines, name):
    return _line_of(lines, r"^\s*class\s+%s\b" % re.escape(name))


def write_notes(question, code, answer_name, out_dir, source=""):
    notes = build_notes(question, code, answer_name, source)
    stem = os.path.splitext(answer_name)[0]
    path = os.path.join(out_dir, "notes_" + stem + ".txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(notes)
    return path
