"""138. Copy List with Random Pointer"""

PROBLEM = dict(
    num=138,
    slug='copy-list-with-random-pointer',
    title='Copy List with Random Pointer',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Each node of a linked list has `val`, `next`, and `random`, which points to any node in the list or `null`. Return a **deep copy**:
new nodes with the same values whose `next` and `random` pointers mirror the original structure, never pointing into the original list.

**Example**
```
Input:  [[7,null],[13,0],[11,4],[10,2],[1,0]]   ([val, index of random])
Output: [[7,null],[13,0],[11,4],[10,2],[1,0]]   (a separate copy)
```

**Constraints**
* `0 <= n <= 1000`; `-10^4 <= Node.val <= 10^4`
""",
    test=r"""
static CopyRandomList solution;

using Node = CopyRandomList::Node;

/** Builds a list from {val, randomIndex} pairs (randomIndex -1 = null). */
static Node* build(const std::vector<std::vector<int>>& spec) {
    std::vector<Node*> nodes;
    for (const std::vector<int>& s : spec) nodes.push_back(new Node(s[0]));
    for (int i = 0; i < std::ssize(spec); ++i) {
        if (i + 1 < std::ssize(spec)) nodes[i]->next = nodes[i + 1];
        if (spec[i][1] >= 0) nodes[i]->random = nodes[spec[i][1]];
    }
    return nodes[0];
}

/** The reverse of build: {val, randomIndex} for every node. */
static std::vector<std::vector<int>> describe(const Node* head) {
    std::map<const Node*, int> index;
    for (const Node* n = head; n != nullptr; n = n->next) index.emplace(n, static_cast<int>(index.size()));
    std::vector<std::vector<int>> out;
    for (const Node* n = head; n != nullptr; n = n->next) {
        out.push_back({n->val, n->random == nullptr ? -1 : index.at(n->random)});
    }
    return out;
}

static void freeList(Node* head) {
    while (head != nullptr) delete std::exchange(head, head->next);
}

TEST(deepCopy) {
    const std::vector<std::vector<int>> spec = {{7, -1}, {13, 0}, {11, 4}, {10, 2}, {1, 0}};
    Node* original = build(spec);
    Node* copy = solution.copyRandomList(original);
    expectEqual(spec, describe(copy));
    expectEqual(spec, describe(original));  // the original must be restored
    for (Node *a = original, *b = copy; a != nullptr; a = a->next, b = b->next) expectTrue(a != b);
    freeList(original);
    freeList(copy);
}

TEST(empty) { expectTrue(solution.copyRandomList(nullptr) == nullptr); }
""",
    versions=[
        dict(
            name='Old-to-new hash map',
            idea='First create a copy of every node in a map, then wire next and random through the map.',
            approach=r"""
**Hash map from original to copy.** Pass 1 creates every copy and stores `original → copy` in a `MyHashMap`. Pass 2 sets
`copy->next = map.at(original->next)` and `copy->random = map.at(original->random)`.

* Time: **O(n)** — two passes with O(1) average lookups.
* Space: **O(n)** — the map.
""",
            code=r"""
class CopyRandomList {
public:
    /** List node with an extra random pointer. */
    struct Node {
        int val;
        Node* next = nullptr;
        Node* random = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* copyRandomList(Node* head) {
        MyHashMap<Node*, Node*> copyOf;
        copyOf[nullptr] = nullptr;
        for (Node* n = head; n != nullptr; n = n->next) copyOf[n] = new Node(n->val);
        for (Node* n = head; n != nullptr; n = n->next) {
            Node* c = copyOf.at(n);
            c->next = copyOf.at(n->next);
            c->random = copyOf.at(n->random);
        }
        return copyOf.at(head);
    }
};
""",
            trace=r"""
function run(spec) {
  const vals = spec.map(s => s[0]), m = new Map();
  vals.forEach((v, i) => { m.set(`#${i}:${v}`, v + "'"); A.step(`Pass 1: create a copy of node #${i} (${v}) and store original → copy.`, A.list('original', vals, { hl: { [i]: 'cur' } }), A.hashTable('original → copy', m, { hl: `#${i}:${v}` })); });
  const cr = spec.map(s => (s[1] < 0 ? 'null' : vals[s[1]] + "'"));
  A.step("Pass 2: copy.next = map[original.next] and copy.random = map[original.random].", A.list('copy', vals.map(v => v + "'"), { hl: vals.map((_, i) => [i, 'ok']) }), A.arr('copy random →', cr, { noIdx: true }));
}
A.scenario('Five nodes', '[[7,null],[13,0],[11,4],[10,2],[1,0]]', () => run([[7, -1], [13, 0], [11, 4], [10, 2], [1, 0]]));
""",
        ),
        dict(
            name='Interleaved copies',
            idea='Weave each copy right after its original, wire randoms via original.random.next, then unweave.',
            approach=r"""
**Three passes, no map.** (1) Insert a copy after every node: `A → A' → B → B' …`. (2) For each original, set
`copy->random = original->random == nullptr ? nullptr : original->random->next`. (3) Split the woven list into the original and the copy.

* Time: **O(n)** — three linear passes.
* Space: **O(1)** — apart from the copied nodes themselves.
""",
            code=r"""
class CopyRandomList {
public:
    /** List node with an extra random pointer. */
    struct Node {
        int val = 0;
        Node* next = nullptr;
        Node* random = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* copyRandomList(Node* head) {
        for (Node* n = head; n != nullptr; n = n->next->next) {
            Node* copy = new Node(n->val);
            copy->next = n->next;
            n->next = copy;
        }
        for (Node* n = head; n != nullptr; n = n->next->next) {
            n->next->random = n->random == nullptr ? nullptr : n->random->next;
        }
        Node dummy(0);
        Node* tail = &dummy;
        for (Node* n = head; n != nullptr; n = n->next) {
            tail->next = n->next;
            tail = tail->next;
            n->next = tail->next;
        }
        return dummy.next;
    }
};
""",
            trace=r"""
function run(spec) {
  const n = spec.length, vals = spec.map(s => s[0]);
  const rnd = spec.map(s => (s[1] < 0 ? 'null' : vals[s[1]]));
  A.step('Each node has a next pointer (the arrows) and a random pointer (listed below it).', A.list('original', vals), A.arr('random →', rnd, { noIdx: true }));
  const woven = []; vals.forEach(v => woven.push(v, v + "'"));
  A.step("Pass 1: insert a copy right after each original: A → A' → B → B' → …", A.list('woven list', woven, { hl: woven.map((_, i) => [i, i % 2 ? 'alt' : '']) }));
  const crnd = [];
  for (let i = 0; i < n; i++) {
    crnd.push(spec[i][1] < 0 ? 'null' : vals[spec[i][1]] + "'");
    A.step(`Pass 2: ${vals[i]}'.random = ${vals[i]}.random.next = ${crnd[i]}. Each original's next is its copy, so no map is needed.`, A.list('woven list', woven, { hl: { [2 * i]: 'cur', [2 * i + 1]: 'alt', ...(spec[i][1] >= 0 ? { [2 * spec[i][1] + 1]: 'ok' } : {}) } }), A.arr("copy random →", crnd, { noIdx: true }));
  }
  A.step('Pass 3: unweave. The originals get their old next pointers back, and the copies link to each other.', A.list('original', vals, { hl: vals.map((_, i) => [i, 'sel']) }), A.list('copy', vals.map(v => v + "'"), { hl: vals.map((_, i) => [i, 'ok']) }), A.arr('copy random →', crnd, { noIdx: true }));
}
A.scenario('Five nodes', '[[7,null],[13,0],[11,4],[10,2],[1,0]]', () => run([[7, -1], [13, 0], [11, 4], [10, 2], [1, 0]]));
""",
        ),
    ],
)
