"""725. Split Linked List in Parts"""

PROBLEM = dict(
    num=725,
    slug='split-linked-list-in-parts',
    title='Split Linked List in Parts',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Split a linked list into `k` consecutive parts whose lengths differ by at most one; earlier parts are never shorter than later ones. Parts can be empty (`null`).

**Example**
```
[1,2,3], k = 5                → [[1],[2],[3],[],[]]
[1,2,3,4,5,6,7,8,9,10], k = 3 → [[1,2,3,4],[5,6,7],[8,9,10]]
```

**Constraints**
* up to `1000` nodes, `1 <= k <= 50`
""",
    test=r"""
static SplitListToParts solution;

static void check(const std::vector<std::vector<int>>& expected, ListNode* head) {
    std::vector<ListNode*> parts = solution.splitListToParts(head, static_cast<int>(expected.size()));
    expectEqual(static_cast<int>(expected.size()), std::ssize(parts));
    for (int i = 0; i < std::ssize(parts); ++i)
        expectEqual(expected[i], parts[i] == nullptr ? std::vector<int>{} : ListNode::toArray(parts[i]));
}

TEST(examples) {
    check({{1}, {2}, {3}, {}, {}}, ListNode::of({1, 2, 3}));
    check({{1, 2, 3, 4}, {5, 6, 7}, {8, 9, 10}}, ListNode::of({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
    check({{}, {}}, nullptr);
}
""",
    versions=[
        dict(
            name='Nodes in an array',
            idea='Copy the nodes into a list and compute where each part begins.',
            approach=r"""
**Direct access.** Part `i` begins at index `i · (n / k) + min(i, n % k)`. The node before each beginning loses its link.

* Time: **O(n + k)** — one pass and one step per part.
* Space: **O(n)** — the array of nodes.
""",
            code=r"""
class SplitListToParts {
public:
    std::vector<ListNode*> splitListToParts(ListNode* head, int k) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        int n = std::ssize(nodes);
        std::vector<ListNode*> parts(k);
        for (int i = 0; i < k; ++i) {
            int start = i * (n / k) + std::min(i, n % k);
            if (start >= n) break;
            parts[i] = nodes[start];
            if (start > 0) nodes[start - 1]->next = nullptr;
        }
        return parts;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, k) {
  const n = a.length, S = []; A.step('Put all nodes into an array.', A.arr('nodes', a)); for (let i = 0; i < k; i++) { const s = i * Math.floor(n / k) + Math.min(i, n % k); if (s < n) S.push(s); A.step(`Part ${i}: ${i} · ${Math.floor(n / k)} + ${Math.min(i, n % k)} = ${s}${s >= n ? ', behind the end: empty' : `, begins with ${a[s]}`}.`, A.arr('nodes', a, { hl: { ...Object.fromEntries(S.map(x => [x, 'ok'])), [s - 1]: 'bad' } }), A.vars({ start: s })); } const P = S.map((s, i) => a.slice(s, S[i + 1])); while (P.length < k) P.push([]); A.step('Cut before each start.', P.map((q, j) => A.list(`part ${j}`, q))); A.step(`${k} parts.`, A.arr('Result', P.map(q => `[${q.join(',')}]`)));
}
A.scenario('One extra node', 'k = 3', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3));
""",
        ),
        dict(
            name='Divide the length',
            idea='Length divided by k gives the size of all parts; the remainder gives one extra node to the first ones.',
            approach=r"""
**Count, then cut.** First count the nodes. Every part has `n / k` nodes, the first `n % k` parts one more. Walk to the last node of each part and cut the link behind it.

* Time: **O(n + k)** — two passes over the list.
* Space: **O(1)** — besides the array of parts.
""",
            code=r"""
class SplitListToParts {
public:
    std::vector<ListNode*> splitListToParts(ListNode* head, int k) {
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        std::vector<ListNode*> parts(k);
        ListNode* node = head;
        for (int i = 0; i < k && node != nullptr; ++i) {
            parts[i] = node;
            int size = n / k + (i < n % k ? 1 : 0);
            for (int s = 1; s < size; ++s) node = node->next;
            ListNode* next = node->next;
            node->next = nullptr;
            node = next;
        }
        return parts;
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, P = []; let i = 0; A.step('Count the nodes first.', A.list('list', a)); A.step(`${n} nodes in ${k} parts: ${Math.floor(n / k)} each, and one more for the first ${n % k}.`, A.vars({ n, k, size: Math.floor(n / k), extra: n % k })); for (let p = 0; p < k; p++) { const s = Math.floor(n / k) + (p < n % k ? 1 : 0), h = Object.fromEntries(a.map((_, j) => [j, j < i ? 'sel' : j < i + s ? 'ok' : ''])); P.push(a.slice(i, i + s)); A.step(s ? `Part ${p} gets ${s} node${s > 1 ? 's' : ''}. Cut behind ${a[i + s - 1]}.` : `Part ${p} stays empty.`, A.list('list', a, { hl: h }), P.map((q, j) => A.list(`part ${j}`, q))); i += s; } A.step(`${k} parts.`, A.arr('Result', P.map(q => `[${q.join(',')}]`)));
}
A.scenario('One extra node', 'k = 3', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3));
A.scenario('More parts than nodes', 'k = 5', () => run([1, 2, 3], 5));
""",
        ),
    ],
)
