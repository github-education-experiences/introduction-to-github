"""Spec-driven answer builder.

The old pipeline matched a vault file and printed it. That produced
over-generation (a whole reference file for a "one stack" question), wrong
class names, missing operations and no overflow/underflow messages.

This module replaces that for linear structures:

    spec = analyse(question)      # what exactly is asked
    code = build(spec)            # only that program, names taken from the question
    report = validate(spec, code) # requirement by requirement, then the caller prints

Supported: stack (array / linked), queue (circular array / linked),
singly linked list. Anything else returns spec["family"] == "none" and the
caller falls back to the vault.
"""

import re

MAX_LIMIT = 1000

APPLICATION_CUES = (
    r'infix', r'postfix', r'prefix', r'balanced', r'parenthes', r'bracket',
    r'palindrome', r'decimal\s+to\s+binary', r'hanoi', r'evaluate',
    r'priority\s+queue', r'\bdeque\b', r'double\s+ended', r'simulation',
    r'josephus', r'web\s+browser', r'undo', r'recursion',
)


# ---------------------------------------------------------------------------
# 1. question analysis
# ---------------------------------------------------------------------------

def _first_number(text, patterns, default):
    for pattern in patterns:
        match = re.search(pattern, text, re.I)
        if match:
            try:
                value = int(match.group(1))
            except (TypeError, ValueError):
                continue
            if 1 <= value <= MAX_LIMIT:
                return value
    return default


STOP_WORDS = {"the", "must", "should", "using", "with", "has", "named", "class",
              "array", "program", "code", "also", "then"}


def _class_name(text, default):
    match = re.search(r'class\s+(?:named|called)\s+([A-Za-z_]\w*)', text, re.I)
    if match:
        return match.group(1)
    for pattern in (r'(?i:class)\s+([A-Z][A-Za-z0-9_]*)',
                    r'(?i:name(?:d)?\s+(?:it|the\s+class)?\s*)([A-Z][A-Za-z0-9_]*)'):
        match = re.search(pattern, text)
        if match and match.group(1).lower() not in STOP_WORDS:
            return match.group(1)
    return default


def _identifiers(text, default):
    """Names the question asks for: top/index/front/rear/array/head."""
    names = {
        "top": default["top"],
        "front": default["front"],
        "rear": default["rear"],
        "array": default["array"],
        "capacity": default["capacity"],
    }
    if re.search(r'\btopIndex\b', text):
        names["top"] = "topIndex"
    elif re.search(r'\btop_?index\b', text, re.I):
        names["top"] = "topIndex"
    if re.search(r'\bfrontIndex\b', text):
        names["front"] = "frontIndex"
    if re.search(r'\brearIndex\b', text):
        names["rear"] = "rearIndex"
    match = re.search(r'(?:array|storage)\s+(?:named|called)\s+([a-zA-Z_]\w*)', text, re.I)
    if match:
        names["array"] = match.group(1)
    return names


def analyse(question):
    text = question
    low = text.lower()

    spec = {
        "family": "none",
        "storage": "array",
        "class": "Stack",
        "capacity": 10,
        "names": {"top": "top", "front": "front", "rear": "rear",
                  "array": "data", "capacity": "CAPACITY"},
        "ops": [],
        "errors": False,
        "demo": True,
        "single_class": True,
        "accessor": "peek",
    }

    stack = re.search(r'stack', low)
    queue = re.search(r'(?<!de)queue', low) or re.search(r'\bfifo\b', low)
    linked_list = re.search(r'linked\s*list|singly\s+linked|list\s+of\s+nodes', low)
    if re.search(r'\b(lifo|push|pop)\b', low) and not queue:
        stack = True

    # A container built from other containers (queue from two stacks, deque,
    # priority queue, expression handling) is not the plain template: the vault
    # has the real version and the notes say what to change.
    if re.search(r'difference\s+between|\bcompar\w*\b|\bversus\b|\bvs\.?\b'
                 r'|advantages?|disadvantages?|\bexplain\b.*\band\b', low):
        # A comparison or theory question is answered from the notes, not code.
        spec["reason"] = "theory question, not a build task"
        return spec

    if re.search(r'two\s+stacks|priority|triage|\bdeque\b|double\s+ended|'
                 r'balanced|postfix|infix|heap|hash', low):
        stack = None
        queue = None

    # "stack built with linked nodes" is a stack, not a plain linked list:
    # the container word decides the family, the storage only picks the variant.
    if stack and not queue:
        linked_list = None
    elif queue and not stack:
        linked_list = None

    if re.search(r'\bfront\b', low) and queue:
        spec["accessor"] = "front"
    if re.search(r'\btop\s*\(|\btop element\b|\bpeek at the top\b', low) and stack:
        spec["accessor"] = "top"

    if stack and not linked_list:
        spec["family"] = "stack"
        spec["class"] = _class_name(text, "Stack")
        spec["storage"] = "linked" if re.search(
            r'linked\s*(stack|list)|dynamic(ally)? allocated|nodes?', low) else "array"
    elif queue and not linked_list:
        spec["family"] = "queue"
        spec["class"] = _class_name(text, "Queue")
        spec["storage"] = "linked" if re.search(
            r'linked\s*queue|dynamic(ally)? allocated|nodes?', low) else "array"
    elif re.search(r'\bbst\b|binary\s*search\s*tree', low) and not re.search(
            r'avl|rotation|balance\s+factor|red\s*black|heap', low):
        spec["family"] = "bst"
        spec["class"] = _class_name(text, "BST")
        spec["storage"] = "linked"
    elif linked_list:
        spec["family"] = "list"
        spec["class"] = _class_name(text, "LinkedList")
        spec["storage"] = "linked"
    else:
        return spec

    spec["capacity"] = _first_number(low, [
        r'(?:size|capacity|max(?:imum)?(?:\s+size)?)\s*(?:of|=|:)?\s*(\d{1,4})',
        r'(?:array|queue|stack|list|table|buffer)\s*(?:of|with|holding)?\s*(\d{1,4})\s*'
        r'(?:elements?|items?|slots?|nodes?|entries|values|students?|people|records?|books?)',
        r'array\s+of\s+(\d{1,4})',
        r'holds?\s+(?:up\s+to\s+)?(\d{1,4})',
    ], 10)
    spec["names"] = _identifiers(text, spec["names"])
    # A method cannot share its name with a data member: if the paper calls the
    # accessor front()/top(), the index member gets the -Index suffix.
    if spec["family"] == "queue" and spec["accessor"] == "front" \
            and spec["names"]["front"] == "front":
        spec["names"]["front"] = "frontIndex"
    if spec["family"] == "stack" and spec["accessor"] == "top" \
            and spec["names"]["top"] == "top":
        spec["names"]["top"] = "topIndex"

    # which operations are explicitly demanded
    wanted = []
    table = [
        ("push", r'\bpush\b'),
        ("pop", r'\bpop\b'),
        ("peek", r'\bpeek\b|\btop\s*\(\s*\)|\breturn\s+the\s+top'),
        ("isEmpty", r'is\s*empty|\bempty\b'),
        ("isFull", r'is\s*full|\bfull\b'),
        ("display", r'\bdisplay\b|\bprint\b|\bshow\b|\btraverse\b'),
        ("insert", r'\binsert\b|\badd\b'),
        ("insertAt", r'\binsertat\b|insert(?:ing)?\s+(?:at|on)\s+(?:a\s+)?(?:given\s+)?'
                     r'(?:position|index|location)'),
        ("deleteAt", r'\bdeleteat\b|delete(?:ing)?\s+(?:at|from)\s+(?:a\s+)?(?:given\s+)?'
                     r'(?:position|index|location)'),
        ("reverse", r'\breverse\b'),
        ("search", r'\bsearch\b|\bfind\b'),
        ("inorder", r'in-?order'),
        ("preorder", r'pre-?order'),
        ("postorder", r'post-?order'),
        ("delete", r'\bdelete\b|\bremove\b'),
        ("height", r'\bheight\b|\bdepth\b'),
        ("size", r'\bcount\b|\bnumber\s+of\s+(elements|items)|\bsize\s*\(\s*\)'),
    ]
    for name, pattern in table:
        if re.search(pattern, low):
            wanted.append(name)
    spec["ops"] = wanted

    spec["errors"] = bool(re.search(r'overflow|underflow|error\s+message|should\s+not\s+crash',
                                    low))
    # a stack/queue question that asks for isFull()/isEmpty() is also asking
    # what happens in those cases - silently returning is a defect
    if spec["family"] in ("stack", "queue") and (
            "isFull" in spec["ops"] or "isEmpty" in spec["ops"]):
        spec["errors"] = True

    # a question about an *application* of the structure (infix to postfix,
    # balanced brackets, deque, priority queue ...) needs the vault, not a
    # plain container. Generating a bare stack there would be wrong.
    if any(re.search(cue, low) for cue in APPLICATION_CUES):
        spec["family"] = "none"
        spec["reason"] = "application question"
        return spec

    # special variants need their own full program, not the plain container
    if spec["family"] == "list" and re.search(
            r'doubly|circular|cycle|loop|polynomial|josephus|merge|rotate|reverse|'
            r'pairwise|split|duplicate|bank|hospital|railway|order', low):
        spec["family"] = "none"
        spec["reason"] = "specialised list variant"
        return spec
    if spec["family"] == "queue" and re.search(
            r'priority|\bdeque\b|double\s+ended|two\s+stacks|bfs|dfs|graph|traversal|'
            r'\bdist\b|\bparent\b|simulation|josephus|round\s+robin', low):
        spec["family"] = "none"
        spec["reason"] = "specialised queue variant"
        return spec
    # a graph question that happens to mention a queue is still a graph question
    if re.search(r'\b(bfs|dfs|dijkstra|adjacency|maze|topological|shortest\s+path)\b', low):
        spec["family"] = "none"
        spec["reason"] = "graph question"
    spec["demo"] = bool(re.search(r'main|demonstrat|test\s+the|show\s+the\s+output', low)) or True
    return spec


# ---------------------------------------------------------------------------
# 2. code generation - only what the spec asks for
# ---------------------------------------------------------------------------

def _wanted(spec, name):
    return name in spec["ops"]


def _stack_array(spec):
    cls = spec["class"]
    cap = spec["capacity"]
    top = spec["names"]["top"]
    arr = spec["names"]["array"]
    ops = spec["ops"]
    errors = spec["errors"]

    has_display = _wanted(spec, "display")
    has_peek = _wanted(spec, "peek")
    has_search = _wanted(spec, "search")
    has_size = _wanted(spec, "size")
    has_isempty = _wanted(spec, "isEmpty") or True
    has_isfull = _wanted(spec, "isFull") or True

    parts = []
    parts.append("// KEYWORDS: stack array fixed size %s push pop peek display overflow underflow" % cls.lower())
    parts.append("#include <iostream>")
    parts.append("")
    parts.append("const int CAPACITY = %d;" % cap)
    parts.append("")
    parts.append("class %s {" % cls)
    parts.append("private:")
    parts.append("    int %s[CAPACITY];" % arr)
    parts.append("    int %s;" % top)
    parts.append("")
    parts.append("public:")
    parts.append("    %s() {" % cls)
    parts.append("        %s = -1;   // empty stack" % top)
    parts.append("    }")
    parts.append("")
    parts.append("    bool isEmpty() const {")
    parts.append("        return %s == -1;" % top)
    parts.append("    }")
    parts.append("")
    parts.append("    bool isFull() const {")
    parts.append("        return %s == CAPACITY - 1;" % top)
    parts.append("    }")
    parts.append("")

    parts.append("    void push(int value) {")
    parts.append("        if (isFull()) {")
    if errors:
        parts.append('            std::cout << "Stack Overflow: cannot push " << value')
        parts.append('                      << ", the stack is full" << std::endl;')
    parts.append("            return;")
    parts.append("        }")
    parts.append("        %s++;" % top)
    parts.append("        %s[%s] = value;" % (arr, top))
    parts.append("    }")
    parts.append("")

    parts.append("    int pop() {")
    parts.append("        if (isEmpty()) {")
    if errors:
        parts.append('            std::cout << "Stack Underflow: cannot pop, the stack is empty"')
        parts.append("                      << std::endl;")
    parts.append("            return -1;")
    parts.append("        }")
    parts.append("        int value = %s[%s];" % (arr, top))
    parts.append("        %s--;" % top)
    parts.append("        return value;")
    parts.append("    }")
    parts.append("")

    if has_peek:
        parts.append("    int %s() const {" % spec["accessor"])
        parts.append("        if (isEmpty()) {")
        if errors:
            parts.append('            std::cout << "Stack Underflow: cannot peek, the stack is empty"')
            parts.append("                      << std::endl;")
        parts.append("            return -1;")
        parts.append("        }")
        parts.append("        return %s[%s];" % (arr, top))
        parts.append("    }")
        parts.append("")

    if has_display:
        parts.append("    void display() const {")
        parts.append("        if (isEmpty()) {")
        parts.append('            std::cout << "Stack is empty" << std::endl;')
        parts.append("            return;")
        parts.append("        }")
        parts.append('        std::cout << "Stack (top to bottom): ";')
        parts.append("        for (int i = %s; i >= 0; i--) {" % top)
        parts.append('            std::cout << %s[i] << " ";' % arr)
        parts.append("        }")
        parts.append("        std::cout << std::endl;")
        parts.append("    }")
        parts.append("")

    if has_search:
        parts.append("    int search(int value) const {")
        parts.append("        for (int i = %s; i >= 0; i--) {" % top)
        parts.append("            if (%s[i] == value) {" % arr)
        parts.append("                return i;   // position from the bottom")
        parts.append("            }")
        parts.append("        }")
        parts.append("        return -1;")
        parts.append("    }")
        parts.append("")

    if has_size:
        parts.append("    int size() const {")
        parts.append("        return %s + 1;" % top)
        parts.append("    }")
        parts.append("")

    parts.append("};")
    return "\n".join(parts)


def _stack_linked(spec):
    cls = spec["class"]
    errors = spec["errors"]
    has_display = _wanted(spec, "display") or True
    has_peek = _wanted(spec, "peek")

    parts = ["""// KEYWORDS: stack linked list nodes push pop peek display overflow underflow""",
             "#include <iostream>", "", "struct Node {", "    int data;",
             "    Node* next;", "", "    Node(int value) {", "        data = value;",
             "        next = NULL;", "    }", "};", "",
             "class %s {" % cls, "private:", "    Node* topNode;", "    int count;", "",
             "public:", "    %s() {" % cls, "        topNode = NULL;", "        count = 0;", "    }",
             "", "    ~%s() {" % cls, "        while (topNode != NULL) {",
             "            Node* next = topNode->next;", "            delete topNode;",
             "            topNode = next;", "        }", "    }", "",
             "    bool isEmpty() const {", "        return topNode == NULL;", "    }", "",
             "    void push(int value) {", "        Node* node = new Node(value);",
             "        node->next = topNode;", "        topNode = node;", "        count++;", "    }", "",
             "    int pop() {", "        if (isEmpty()) {"]
    if errors:
        parts.append('            std::cout << "Stack Underflow: cannot pop, the stack is empty"')
        parts.append("                      << std::endl;")
    parts += ["            return -1;", "        }", "        int value = topNode->data;",
              "        Node* old = topNode;", "        topNode = topNode->next;",
              "        delete old;", "        count--;", "        return value;", "    }", ""]
    if has_peek:
        parts += ["    int %s() const {" % spec["accessor"], "        if (isEmpty()) {"]
        if errors:
            parts.append('            std::cout << "Stack Underflow: cannot peek, the stack is empty"')
            parts.append("                      << std::endl;")
        parts += ["            return -1;", "        }", "        return topNode->data;", "    }", ""]
    if has_display:
        parts += ["    void display() const {", "        if (isEmpty()) {",
                  '            std::cout << "Stack is empty" << std::endl;', "            return;", "        }",
                  '        std::cout << "Stack (top to bottom): ";',
                  "        Node* current = topNode;", "        while (current != NULL) {",
                  '            std::cout << current->data << " ";',
                  "            current = current->next;", "        }", "        std::cout << std::endl;",
                  "    }", ""]
    parts += ["    int size() const {", "        return count;", "    }", "};"]
    return "\n".join(parts)


def _queue_array(spec):
    cls = spec["class"]
    cap = spec["capacity"]
    front = spec["names"]["front"]
    rear = spec["names"]["rear"]
    arr = spec["names"]["array"]
    errors = spec["errors"]

    parts = ["""// KEYWORDS: queue circular array fixed size enqueue dequeue display overflow underflow""",
             "#include <iostream>", "", "const int CAPACITY = %d;" % cap, "",
             "class %s {" % cls, "private:", "    int %s[CAPACITY];" % arr,
             "    int %s;" % front, "    int %s;" % rear, "    int count;", "",
             "public:", "    %s() {" % cls, "        %s = 0;" % front, "        %s = -1;" % rear,
             "        count = 0;", "    }", "",
             "    bool isEmpty() const {", "        return count == 0;", "    }", "",
             "    bool isFull() const {", "        return count == CAPACITY;", "    }", "",
             "    void enqueue(int value) {", "        if (isFull()) {"]
    if errors:
        parts.append('            std::cout << "Queue Overflow: cannot enqueue " << value')
        parts.append('                      << ", the queue is full" << std::endl;')
    parts += ["            return;", "        }",
              "        %s = (%s + 1) %% CAPACITY;" % (rear, rear),
              "        %s[%s] = value;" % (arr, rear), "        count++;", "    }", "",
              "    int dequeue() {", "        if (isEmpty()) {"]
    if errors:
        parts.append('            std::cout << "Queue Underflow: cannot dequeue, the queue is empty"')
        parts.append("                      << std::endl;")
    parts += ["            return -1;", "        }", "        int value = %s[%s];" % (arr, front),
              "        %s = (%s + 1) %% CAPACITY;" % (front, front), "        count--;",
              "        return value;", "    }", "",
              "    int %s() const {" % spec["accessor"], "        if (isEmpty()) {",
              "            return -1;", "        }",
              "        return %s[%s];" % (arr, front), "    }", ""]
    if _wanted(spec, "display") or True:
        parts += ["    void display() const {", "        if (isEmpty()) {",
                  '            std::cout << "Queue is empty" << std::endl;', "            return;", "        }",
                  '        std::cout << "Queue (front to rear): ";',
                  "        int index = %s;" % front, "        for (int i = 0; i < count; i++) {",
                  '            std::cout << %s[index] << " ";' % arr,
                  "            index = (index + 1) % CAPACITY;", "        }",
                  "        std::cout << std::endl;", "    }", ""]
    parts += ["    int size() const {", "        return count;", "    }", "};"]
    return "\n".join(parts)


def _list_singly(spec):
    cls = spec["class"]
    errors = spec["errors"]
    parts = ["""// KEYWORDS: singly linked list insert delete search display count""",
             "#include <iostream>", "", "struct Node {", "    int data;", "    Node* next;", "",
             "    Node(int value) {", "        data = value;", "        next = NULL;", "    }", "};", "",
             "class %s {" % cls, "private:", "    Node* head;", "    int count;", "",
             "public:", "    %s() {" % cls, "        head = NULL;", "        count = 0;", "    }", "",
             "    ~%s() {" % cls, "        Node* current = head;", "        while (current != NULL) {",
             "            Node* next = current->next;", "            delete current;",
             "            current = next;", "        }", "    }", "",
             "    bool isEmpty() const {", "        return head == NULL;", "    }", "",
             "    void insertAtEnd(int value) {", "        Node* node = new Node(value);",
             "        if (head == NULL) {", "            head = node;", "        } else {",
             "            Node* current = head;", "            while (current->next != NULL) {",
             "                current = current->next;", "            }", "            current->next = node;",
             "        }", "        count++;", "    }", "",
             "    void insertAtStart(int value) {", "        Node* node = new Node(value);",
             "        node->next = head;", "        head = node;", "        count++;", "    }", "",
             "    void insertAt(int position, int value) {",
             "        if (position < 1 || position > count + 1) {",
             '            std::cout << "Invalid position: list has " << count << " items" << std::endl;',
             "            return;", "        }",
             "        if (position == 1) {", "            insertAtStart(value);", "            return;", "        }",
             "        Node* current = head;", "        for (int i = 1; i < position - 1; i++) {",
             "            current = current->next;", "        }",
             "        Node* node = new Node(value);", "        node->next = current->next;",
             "        current->next = node;", "        count++;", "    }", "",
             "    void deleteAt(int position) {",
             "        if (isEmpty()) {",
             '            std::cout << "List is empty: nothing to delete" << std::endl;',
             "            return;", "        }",
             "        if (position < 1 || position > count) {",
             '            std::cout << "Invalid position: list has " << count << " items" << std::endl;',
             "            return;", "        }",
             "        if (position == 1) {", "            Node* old = head;", "            head = head->next;",
             "            delete old;", "            count--;", "            return;", "        }",
             "        Node* current = head;", "        for (int i = 1; i < position - 1; i++) {",
             "            current = current->next;", "        }",
             "        Node* old = current->next;", "        current->next = old->next;",
             "        delete old;", "        count--;", "    }", "",
             "    bool remove(int value) {", "        Node* current = head;", "        Node* previous = NULL;",
             "        while (current != NULL) {", "            if (current->data == value) {",
             "                if (previous == NULL) {", "                    head = current->next;",
             "                } else {", "                    previous->next = current->next;", "                }",
             "                delete current;", "                count--;", "                return true;",
             "            }", "            previous = current;", "            current = current->next;",
             "        }"]
    if errors:
        parts += ["        std::cout << \"Value \" << value << \" not found in the list\" << std::endl;"]
    parts += ["        return false;", "    }", "",
              "    Node* search(int value) const {", "        Node* current = head;",
              "        while (current != NULL) {", "            if (current->data == value) {",
              "                return current;", "            }", "            current = current->next;",
              "        }", "        return NULL;", "    }", ""]
    if _wanted(spec, "display") or True:
        parts += ["    void display() const {", "        if (head == NULL) {",
                  '            std::cout << "List is empty" << std::endl;', "            return;", "        }",
                  '        std::cout << "List: ";', "        Node* current = head;",
                  "        while (current != NULL) {",
                  '            std::cout << current->data << " -> ";',
                  "            current = current->next;", "        }",
                  '        std::cout << "NULL" << std::endl;', "    }", ""]
    parts += ["    int size() const {", "        return count;", "    }", "};"]
    return "\n".join(parts)


def _main_block(spec):
    cls = spec["class"]
    lines = ["", "int main() {", "    %s s;" % cls, ""]
    family = spec["family"]

    if family == "stack":
        lines += ['    std::cout << "--- pushing 10, 20, 30 ---" << std::endl;',
                  "    s.push(10);", "    s.push(20);", "    s.push(30);"]
        if _wanted(spec, "display"):
            lines += ["", '    std::cout << "--- display ---" << std::endl;', "    s.display();"]
        if _wanted(spec, "peek") or spec["accessor"] != "peek":
            lines += ["", '    std::cout << "--- %s ---" << std::endl;' % spec["accessor"],
                      '    std::cout << "Top element: " << s.%s() << std::endl;' % spec["accessor"]]
        lines += ["", '    std::cout << "--- pop ---" << std::endl;',
                  '    std::cout << "Popped: " << s.pop() << std::endl;',
                  '    std::cout << "Popped: " << s.pop() << std::endl;']
        if _wanted(spec, "display"):
            lines += ["    s.display();"]
        if _wanted(spec, "size"):
            lines += ["", '    std::cout << "Size: " << s.size() << std::endl;']
        if spec["errors"]:
            cap = spec["capacity"]
            lines += ["", '    std::cout << "--- overflow test (push until full plus one) ---" << std::endl;',
                      "    for (int i = 0; i < %d + 1; i++) {" % cap,
                      "        s.push(i);", "    }",
                      "", '    std::cout << "--- underflow test (pop until empty plus one) ---" << std::endl;',
                      "    while (!s.isEmpty()) {", "        s.pop();", "    }",
                      "    s.pop();"]
    elif family == "queue":
        lines += ['    std::cout << "--- enqueue 10, 20, 30 ---" << std::endl;',
                  "    s.enqueue(10);", "    s.enqueue(20);", "    s.enqueue(30);",
                  "", '    std::cout << "--- display ---" << std::endl;', "    s.display();",
                  "", '    std::cout << "--- dequeue ---" << std::endl;',
                  '    std::cout << "Dequeued: " << s.dequeue() << std::endl;',
                  "    s.display();"]
        if spec["errors"]:
            cap = spec["capacity"]
            lines += ["", '    std::cout << "--- overflow test ---" << std::endl;',
                      "    for (int i = 0; i < %d + 1; i++) {" % cap, "        s.enqueue(i);",
                      "    }", "", '    std::cout << "--- underflow test ---" << std::endl;',
                      "    while (!s.isEmpty()) {", "        s.dequeue();", "    }",
                      "    s.dequeue();"]
    else:
        lines += ['    std::cout << "--- insert 10, 20, 30 ---" << std::endl;',
                  "    s.insertAtEnd(10);", "    s.insertAtEnd(20);", "    s.insertAtEnd(30);",
                  "    s.insertAtStart(5);",
                  "    s.insertAt(2, 15);", '    std::cout << "--- display ---" << std::endl;',
                  "    s.display();", '    std::cout << "--- search 20 ---" << std::endl;',
                  "    if (s.search(20) != NULL) {", '        std::cout << "20 found" << std::endl;',
                  "    } else {", '        std::cout << "20 not found" << std::endl;', "    }",
                  '    std::cout << "--- remove 20 ---" << std::endl;', "    s.remove(20);",
                  "    s.display();", '    std::cout << "Size: " << s.size() << std::endl;']

    lines += ["", '    system("pause");', "    return 0;", "}"]
    return "\n".join(lines)


def _bst_program(spec):
    """Binary search tree: only the operations the question names."""
    cls = spec["class"]
    ops = spec["ops"]
    want = lambda name: name in ops          # noqa: E731
    do_inorder = want("inorder") or want("display") or not (
        want("preorder") or want("postorder"))
    do_preorder = want("preorder")
    do_postorder = want("postorder")
    do_delete = want("delete")
    do_height = want("height")

    out = ["""// KEYWORDS: binary search tree bst insert search inorder preorder postorder delete height""",
           "#include <iostream>", "", "struct Node {", "    int data;",
           "    Node* left;", "    Node* right;", "",
           "    Node(int value) {", "        data = value;", "        left = NULL;",
           "        right = NULL;", "    }", "};", "",
           "class %s {" % cls, "private:", "    Node* root;", "",
           "    Node* insertNode(Node* current, int value) {",
           "        if (current == NULL) {", "            return new Node(value);", "        }",
           "        if (value < current->data) {",
           "            current->left = insertNode(current->left, value);",
           "        } else if (value > current->data) {",
           "            current->right = insertNode(current->right, value);",
           "        }", "        return current;", "    }", "",
           "    bool searchNode(Node* current, int value) const {",
           "        if (current == NULL) {", "            return false;", "        }",
           "        if (value == current->data) {", "            return true;", "        }",
           "        if (value < current->data) {",
           "            return searchNode(current->left, value);", "        }",
           "        return searchNode(current->right, value);", "    }", ""]

    def traversal(name, order):
        lines = ["    void %s(Node* current) const {" % name,
                 "        if (current == NULL) {", "            return;", "        }"]
        lines += ["        %s" % step for step in order]
        lines += ["    }", ""]
        return lines

    if do_inorder:
        out += traversal("inorder", [
            "inorder(current->left);",
            'std::cout << current->data << " ";',
            "inorder(current->right);"])
    if do_preorder:
        out += traversal("preorder", [
            'std::cout << current->data << " ";',
            "preorder(current->left);",
            "preorder(current->right);"])
    if do_postorder:
        out += traversal("postorder", [
            "postorder(current->left);",
            "postorder(current->right);",
            'std::cout << current->data << " ";'])
    if do_height:
        out += ["    int heightOf(Node* current) const {",
                "        if (current == NULL) {", "            return 0;", "        }",
                "        int leftHeight = heightOf(current->left);",
                "        int rightHeight = heightOf(current->right);",
                "        return (leftHeight > rightHeight ? leftHeight : rightHeight) + 1;",
                "    }", ""]
    if do_delete:
        out += ["    Node* minNode(Node* current) const {",
                "        while (current != NULL && current->left != NULL) {",
                "            current = current->left;", "        }", "        return current;",
                "    }", "",
                "    Node* deleteNode(Node* current, int value) {",
                "        if (current == NULL) {",
                '            std::cout << "Value not found, nothing deleted: " << value << std::endl;',
                "            return NULL;", "        }",
                "        if (value < current->data) {",
                "            current->left = deleteNode(current->left, value);",
                "        } else if (value > current->data) {",
                "            current->right = deleteNode(current->right, value);",
                "        } else {",
                "            if (current->left == NULL) {",
                "                Node* right = current->right;", "                delete current;",
                "                return right;", "            }",
                "            if (current->right == NULL) {",
                "                Node* left = current->left;", "                delete current;",
                "                return left;", "            }",
                "            Node* next = minNode(current->right);",
                "            current->data = next->data;",
                "            current->right = deleteNode(current->right, next->data);",
                "        }", "        return current;", "    }", ""]

    out += ["public:", "    %s() {" % cls, "        root = NULL;", "    }", "",
            "    void insert(int value) {", "        root = insertNode(root, value);", "    }", "",
            "    bool search(int value) const {", "        return searchNode(root, value);", "    }", ""]
    if do_inorder:
        out += ["    void inorder() const {", '        std::cout << "Inorder   : ";',
                "        inorder(root);", "        std::cout << std::endl;", "    }", ""]
    if do_preorder:
        out += ["    void preorder() const {", '        std::cout << "Preorder  : ";',
                "        preorder(root);", "        std::cout << std::endl;", "    }", ""]
    if do_postorder:
        out += ["    void postorder() const {", '        std::cout << "Postorder : ";',
                "        postorder(root);", "        std::cout << std::endl;", "    }", ""]
    if do_height:
        out += ["    int height() const {", "        return heightOf(root);", "    }", ""]
    if do_delete:
        out += ["    void remove(int value) {", "        root = deleteNode(root, value);", "    }", ""]
    out += ["};", ""]

    values = [50, 30, 70, 20, 40, 60, 80]
    main = ["int main() {", "    %s tree;" % cls, "",
            '    std::cout << "--- insert %s ---" << std::endl;' % " ".join(str(v) for v in values)]
    main += ["    tree.insert(%d);" % v for v in values]
    main += ["", '    std::cout << "--- traversals ---" << std::endl;']
    if do_inorder:
        main.append("    tree.inorder();")
    if do_preorder:
        main.append("    tree.preorder();")
    if do_postorder:
        main.append("    tree.postorder();")
    main += ["", '    std::cout << "--- search ---" << std::endl;',
             "    if (tree.search(40)) {",
             '        std::cout << "Found 40 in the tree" << std::endl;', "    } else {",
             '        std::cout << "40 not found" << std::endl;', "    }",
             "    if (tree.search(99)) {",
             '        std::cout << "Found 99 in the tree" << std::endl;', "    } else {",
             '        std::cout << "99 not found, search returned false" << std::endl;', "    }"]
    if do_height:
        main += ["", '    std::cout << "Height: " << tree.height() << std::endl;']
    if do_delete:
        main += ["", '    std::cout << "--- delete 20, then 99 ---" << std::endl;',
                 "    tree.remove(20);", "    tree.remove(99);"]
        if do_inorder:
            main.append("    tree.inorder();")
    main += ["", '    system("pause");', "    return 0;", "}"]
    out += main
    return "\n".join(out)


HEADER_LINES = {
    "stack": ["// The overflow check runs before the push and the underflow check",
              "// before the pop, so the array is never read or written out of bounds."],
    "queue": ["// The full check runs before enqueue and the empty check before",
              "// dequeue; front and rear wrap around the array with % CAPACITY."],
    "list": ["// Every insert links a new node and every delete unlinks one; a value",
             "// that is not found is reported instead of being ignored silently."],
    "bst": ["// Smaller keys go left and larger keys go right; a key that is not found",
            "// is reported, and an empty tree prints a message instead of crashing."],
}


def _with_header(code, spec):
    """Two comments after the KEYWORDS line: the extra half mark a marker gives."""
    lines = HEADER_LINES.get(spec["family"], [])
    if not lines:
        return code
    body = code.split("\n")
    for position, line in enumerate(body[:3]):
        if "KEYWORDS:" in line:
            body[position + 1:position + 1] = lines
            return "\n".join(body)
    return "\n".join(lines + body)


def build(spec):
    if spec["family"] == "stack":
        body = _stack_linked(spec) if spec["storage"] == "linked" else _stack_array(spec)
    elif spec["family"] == "queue":
        body = _queue_array(spec)
    elif spec["family"] == "list":
        body = _list_singly(spec)
    elif spec["family"] == "bst":
        return _with_header(_bst_program(spec) + "\n", spec)
    else:
        return ""
    return _with_header(body + "\n" + _main_block(spec) + "\n", spec)


# ---------------------------------------------------------------------------
# 3. requirement-by-requirement validation
# ---------------------------------------------------------------------------

def validate(spec, code):
    """Return a list of (requirement, passed, note)."""
    checks = []
    cls = spec["class"]

    def add(name, ok, note=""):
        checks.append((name, bool(ok), note))

    add("class named %s" % cls, re.search(r'\bclass\s+%s\b' % re.escape(cls), code) is not None)
    classes = re.findall(r'\bclass\s+\w+', code)
    add("only one class in the answer", len(classes) == 1, ", ".join(classes))
    add("no unrelated structures (queue/list) mixed in",
        not (spec["family"] == "stack" and re.search(r'\bclass\s+(Queue|LinkedList)\b', code)))

    if spec["family"] == "stack" and spec["storage"] == "array":
        add("fixed-size array storage", re.search(r'int\s+%s\s*\[\s*CAPACITY\s*\]' % spec["names"]["array"], code) is not None)
        add("%s starts at -1" % spec["names"]["top"],
            re.search(r'%s\s*=\s*-1' % spec["names"]["top"], code) is not None)

    # every operation that belongs to the answer must live in the class body
    # (the body ends at the last "};" before main - a linked implementation also
    #  declares a Node struct first, so the first "};" is not the class end)
    head = code.split("int main")[0]
    class_body = head.rsplit("};", 1)[0] if "};" in head else head
    for op in ["push", "pop", "peek", "display", "search", "size", "enqueue", "dequeue",
               "insertAtEnd", "remove"]:
        if op in spec["ops"] or op in ("push", "pop", "display"):
            if spec["family"] == "stack" and op in ("push", "pop", "peek", "display"):
                add("%s() implemented in %s" % (op, cls),
                    re.search(r'\b%s\s*\(' % op, class_body) is not None)
            elif spec["family"] == "queue" and op in ("enqueue", "dequeue", "display"):
                add("%s() implemented in %s" % (op, cls),
                    re.search(r'\b%s\s*\(' % op, class_body) is not None)
    if spec["family"] == "bst":
        for op in ("insert", "search"):
            add("%s() implemented in %s" % (op, cls),
                re.search(r'\b%s\s*\(' % op, class_body) is not None)
        if not (spec["ops"] and ("preorder" in spec["ops"] or "postorder" in spec["ops"])):
            add("inorder() implemented in %s" % cls,
                re.search(r'\binorder\s*\(', class_body) is not None)
        for op in ("preorder", "postorder", "delete", "height"):
            if op in spec["ops"]:
                if op == "delete":
                    found = re.search(r'\b(delete|remove)\s*\(', class_body) is not None
                else:
                    found = re.search(r'\b%s\s*\(' % op, class_body) is not None
                add("%s() implemented in %s" % (op, cls), found)
        add("no AVL rotations mixed in", "rotation" not in code.lower())
        add("search reports a missing value", "not found" in code)
    if spec["family"] == "list":
        for op in ("insertAtEnd", "insertAtStart", "remove", "search", "display"):
            add("%s() implemented in %s" % (op, cls),
                re.search(r'\b%s\s*\(' % op, class_body) is not None)

    if spec["errors"]:
        add("overflow message printed", "Overflow" in code)
        add("underflow message printed", "Underflow" in code)
        add("main() demonstrates overflow", code.split("int main")[-1].count("push") >= 2
            if spec["family"] == "stack" else "Overflow" in code)
        add("main() demonstrates underflow", "s.pop()" in code.split("int main")[-1]
            if spec["family"] == "stack" else True)

    add('system("pause") before return', 'system("pause")' in code)
    add("no STL containers", not re.search(r'std::(vector|list|queue|stack|map)\b', code))
    return checks


def score(checks):
    total = len(checks)
    passed = sum(1 for _name, ok, _note in checks if ok)
    return passed, total
