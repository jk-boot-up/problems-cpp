"""430. Flatten a Multilevel Doubly Linked List"""

PROBLEM = dict(
    num=430,
    slug='flatten-a-multilevel-doubly-linked-list',
    title='Flatten a Multilevel Doubly Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
A doubly linked list may have child lists, which may have children too. Bring all nodes to one level: a child list follows directly after its parent node. Return the head; all child pointers must be null.

**Example**
```
1-2-3-4-5-6, child of 3: 7-8-9-10, child of 8: 11-12
→ 1-2-3-7-8-11-12-9-10-4-5-6
```

**Constraints**
* up to `1000` nodes
""",
    test=r"""
static FlattenMultilevelList solution;

/* The nodes live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<FlattenMultilevelList::Node> nodes;

static FlattenMultilevelList::Node* list(const std::vector<int>& values) {
    FlattenMultilevelList::Node* head = nullptr;
    FlattenMultilevelList::Node* last = nullptr;
    for (int v : values) {
        FlattenMultilevelList::Node* n = &nodes.emplace_back(v);
        n->prev = last;
        if (last == nullptr) head = n;
        else last->next = n;
        last = n;
    }
    return head;
}

static std::vector<int> read(FlattenMultilevelList::Node* n) {
    std::vector<int> out;
    for (; n != nullptr; n = n->next) {
        expectTrue(n->child == nullptr);
        if (n->next != nullptr) expectTrue(n == n->next->prev);
        out.push_back(n->val);
    }
    return out;
}

TEST(examples) {
    FlattenMultilevelList::Node* a = list({1, 2, 3, 4, 5, 6});
    FlattenMultilevelList::Node* b = list({7, 8, 9, 10});
    FlattenMultilevelList::Node* c = list({11, 12});
    a->next->next->child = b;
    b->next->child = c;
    expectEqual({1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6}, read(solution.flatten(a)));
    FlattenMultilevelList::Node* d = list({1, 2});
    d->child = list({3});
    expectEqual({1, 3, 2}, read(solution.flatten(d)));
    expectTrue(solution.flatten(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Depth-first with a stack',
            idea='Remember the successor on a stack while visiting the child list first.',
            approach=r"""
**Preorder.** The wanted order is the preorder of a tree in which `child` comes before `next`. Push `next` first, then `child`, so that the child is taken first, and link every popped node behind the previous one.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class FlattenMultilevelList {
public:
    struct Node {
        int val = 0;
        Node* prev = nullptr;
        Node* next = nullptr;
        Node* child = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* flatten(Node* head) {
        std::stack<Node*> stack;
        if (head != nullptr) stack.push(head);
        Node* last = nullptr;
        while (!stack.empty()) {
            Node* n = stack.top();
            stack.pop();
            if (n->next != nullptr) stack.push(n->next);
            if (n->child != nullptr) stack.push(n->child);
            n->child = nullptr;
            n->prev = last;
            if (last != nullptr) last->next = n;
            last = n;
        }
        return head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L, C) {
  const nx = {}; L.forEach(l => l.forEach((x, i) => (nx[x] = l[i + 1]))); const s = [L[0][0]], o = []; A.step('The stack holds nodes that still have to be visited.', L.map((l, i) => A.list(i ? `child of ${Object.keys(C).find(k => C[k] === i)}` : 'main list', l)), A.stack('stack', s)); while (s.length) { const x = s.pop(), p = []; if (nx[x]) { s.push(nx[x]); p.push(`next ${nx[x]}`); } if (C[x] !== undefined) { s.push(L[C[x]][0]); p.push(`child ${L[C[x]][0]}`); } o.push(x); A.step(`Take ${x}${p.length ? ` and push ${p.join(', then ')}` : ''}.`, A.stack('stack', s), A.list('flat list', o, { hl: { [o.length - 1]: 'ok' } })); } A.step('The stack is empty.', A.list('Result', o));
}
A.scenario('Two levels deep', '12 nodes', () => run([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10], [11, 12]], { 3: 1, 8: 2 }));
""",
        ),
        dict(
            name='Insert child lists on the way',
            idea='At a node with a child, put the child list between the node and its successor, then simply go on.',
            approach=r"""
**In place.** Walk along the list. When a node has a child, find the tail of the child list, connect it with the node's successor, and connect the node with the child. The walk then passes through the inserted nodes and finds deeper children by itself.

* Time: **O(n)** — each node is passed once by the walk and at most once when looking for a tail.
* Space: **O(1)**
""",
            code=r"""
class FlattenMultilevelList {
public:
    struct Node {
        int val = 0;
        Node* prev = nullptr;
        Node* next = nullptr;
        Node* child = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* flatten(Node* head) {
        for (Node* at = head; at != nullptr; at = at->next) {
            if (at->child == nullptr) continue;
            Node* tail = at->child;
            while (tail->next != nullptr) tail = tail->next;
            tail->next = at->next;
            if (at->next != nullptr) at->next->prev = tail;
            at->next = at->child;
            at->child->prev = at;
            at->child = nullptr;
        }
        return head;
    }
};
""",
            trace=r"""
function run(L, C) {
  let m = L[0].slice(); const ch = { ...C }; const V = h => [A.list('main list', m, { hl: h }), Object.entries(ch).map(([p, k]) => A.list(`child of ${p}`, L[k]))]; A.step('Walk along the list and look for children.', V({})); for (let i = 0; i < m.length; i++) { const x = m[i]; if (ch[x] === undefined) continue; const c = L[ch[x]]; A.step(`${x} has a child list with the tail ${c.at(-1)}.`, V({ [i]: 'cur' })); delete ch[x]; m = [...m.slice(0, i + 1), ...c, ...m.slice(i + 1)]; A.step(`Insert it between ${x} and ${m[i + c.length + 1] ?? 'the end'}.`, V(Object.fromEntries(c.map((_, k) => [i + 1 + k, 'ok'])))); } A.step('No child is left.', A.list('Result', m));
}
A.scenario('Two levels deep', '12 nodes', () => run([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10], [11, 12]], { 3: 1, 8: 2 }));
A.scenario('Two children', '7 nodes', () => run([[1, 2, 3], [4, 5], [6, 7]], { 1: 1, 3: 2 }));
""",
        ),
    ],
)
