"""25. Reverse Nodes in k-Group"""

PROBLEM = dict(
    num=25,
    slug='reverse-nodes-in-k-group',
    title='Reverse Nodes in k-Group',
    diff='Hard',
    topic='Linked List',
    spec=r"""
Reverse the nodes of a linked list `k` at a time and return the new head. If the number of remaining nodes is less than `k`,
leave them as they are. Only change the links, not the values.

**Example 1**
```
Input:  head = 1 → 2 → 3 → 4 → 5, k = 2
Output: 2 → 1 → 4 → 3 → 5
```

**Example 2**
```
Input:  head = 1 → 2 → 3 → 4 → 5, k = 3
Output: 3 → 2 → 1 → 4 → 5
```

**Constraints**
* `1 <= k <= n <= 5000`

**Follow-up:** O(1) extra memory.
""",
    test=r"""
static ReverseKGroup solution;

TEST(pairs) {
    expectEqual({2, 1, 4, 3, 5}, ListNode::toArray(solution.reverseKGroup(ListNode::of({1, 2, 3, 4, 5}), 2)));
}

TEST(triples) {
    expectEqual({3, 2, 1, 4, 5}, ListNode::toArray(solution.reverseKGroup(ListNode::of({1, 2, 3, 4, 5}), 3)));
}

TEST(kOne) { expectEqual({1, 2}, ListNode::toArray(solution.reverseKGroup(ListNode::of({1, 2}), 1))); }
""",
    versions=[
        dict(
            name='Nodes in an array',
            idea='Put all nodes into a list, reverse each complete group there, and link them again.',
            approach=r"""
**Index instead of pointers.** With direct access to every node, reversing a group is a loop with two indices. Afterwards, connect each node to the next one. The nodes themselves are moved, not their values.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the list of nodes.
""",
            code=r"""
class ReverseKGroup {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        for (int start = 0; start + k <= std::ssize(nodes); start += k)
            std::reverse(nodes.begin() + start, nodes.begin() + start + k);
        for (int i = 0; i < std::ssize(nodes); ++i) nodes[i]->next = i + 1 < std::ssize(nodes) ? nodes[i + 1] : nullptr;
        return nodes.empty() ? nullptr : nodes.front();
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L, k) {
  const a = L.slice(), H = {}; A.step('Collect all nodes in an array.', A.list('list', L)); A.step(`Reverse complete groups of ${k}.`, A.arr('nodes', a)); for (let s = 0; s < a.length; s += k) { if (s + k > a.length) { A.step(`Only ${a.length - s} node${a.length - s > 1 ? 's are' : ' is'} left: keep the order.`, A.arr('nodes', a, { range: [s, a.length - 1], hl: H })); break; } a.splice(s, k, ...a.slice(s, s + k).reverse()); for (let i = s; i < s + k; i++) H[i] = 'ok'; A.step(`Group from ${s} to ${s + k - 1} is reversed.`, A.arr('nodes', a, { range: [s, s + k - 1], hl: H })); } A.step('Link each node to the next one.', A.list('Result', a));
}
A.scenario('Groups of two', 'k = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('Groups of three', 'k = 3', () => run([1, 2, 3, 4, 5, 6, 7], 3));
""",
        ),
        dict(
            name='Iterative group reversal',
            idea='For each full group of k nodes, reverse it in place and stitch it between the previous group and the rest.',
            approach=r"""
**Group by group.** `groupPrev` is the node before the current group. Check that `k` nodes follow; if not, stop. Reverse those `k`
nodes with the usual three-pointer loop, then connect `groupPrev` to the new group head and the old group head (now the tail) to
the next group. Move `groupPrev` to that tail.

* Time: **O(n)** — each node is checked once and reversed once.
* Space: **O(1)** — a fixed number of pointers.
""",
            code=r"""
class ReverseKGroup {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* groupPrev = dummy;
        while (true) {
            ListNode* kth = groupPrev;
            for (int i = 0; i < k && kth != nullptr; ++i) kth = kth->next;
            if (kth == nullptr) break;
            ListNode* groupNext = kth->next;
            ListNode* prev = groupNext;
            ListNode* cur = groupPrev->next;
            while (cur != groupNext) {
                ListNode* next = cur->next;
                cur->next = prev;
                prev = cur;
                cur = next;
            }
            ListNode* oldHead = groupPrev->next;
            groupPrev->next = kth;
            groupPrev = oldHead;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(vals, k) {
  const a = vals.slice();
  A.step(`Split the list into groups of ${k}. Full groups get reversed; a short last group stays as it is.`, A.list('list', a, { hl: a.map((_, i) => [i, Math.floor(i / k) % 2 ? 'alt' : 'sel']) }));
  for (let s = 0; ; s += k) {
    if (s + k > a.length) { A.step(`Only ${a.length - s} node${a.length - s === 1 ? '' : 's'} left, fewer than ${k}. Leave them unchanged.`, A.list('list', a, { range: [s, a.length - 1] })); break; }
    A.step(`Group ${s / k + 1}: nodes ${a.slice(s, s + k).join(', ')}. Reverse their links.`, A.list('list', a, { range: [s, s + k - 1], hl: { [s]: 'cur', [s + k - 1]: 'cur' } }));
    const g = a.slice(s, s + k).reverse(); a.splice(s, k, ...g);
    A.step(`Reversed and stitched back in: the previous group now points to ${g[0]}, and ${g[k - 1]} points to the next group.`, A.list('list', a, { range: [s, s + k - 1], hl: [...Array(k).keys()].map(t => [s + t, 'ok']) }));
  }
  A.step(`Result: ${a.join(' → ')}.`, A.text('Result', a.join(' → '), 'ok'));
}
A.scenario('k = 2', '1→2→3→4→5', () => run([1, 2, 3, 4, 5], 2));
A.scenario('k = 3', '1→2→3→4→5', () => run([1, 2, 3, 4, 5], 3));
""",
        ),
    ],
)
