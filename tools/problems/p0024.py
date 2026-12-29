"""24. Swap Nodes in Pairs"""

PROBLEM = dict(
    num=24,
    slug='swap-nodes-in-pairs',
    title='Swap Nodes in Pairs',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Swap every two adjacent nodes of a linked list and return its head. Change the links, not the values.

**Example**
```
1 → 2 → 3 → 4 becomes 2 → 1 → 4 → 3,   1 stays 1,   (empty) stays empty
```

**Constraints**
* `0 <= n <= 100`
""",
    test=r"""
static SwapNodesInPairs solution;

TEST(examples) {
    expectEqual({2, 1, 4, 3}, ListNode::toArray(solution.swapPairs(ListNode::of({1, 2, 3, 4}))));
    expectEqual({2, 1, 3}, ListNode::toArray(solution.swapPairs(ListNode::of({1, 2, 3}))));
    expectTrue(solution.swapPairs(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Swap the first two nodes and let a call handle the rest.',
            approach=r"""
**Pair plus solved rest.** The second node becomes the new head and points to the first. The first one points to the result for everything behind the pair. With fewer than two nodes, nothing changes.

* Time: **O(n)** — one call per pair.
* Space: **O(n)** — recursion depth `n / 2`.
""",
            code=r"""
class SwapNodesInPairs {
public:
    ListNode* swapPairs(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;
        ListNode* second = head->next;
        head->next = swapPairs(second->next);
        second->next = head;
        return second;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  const n = L.length, K = []; A.step('Take two nodes per call.', A.list('list', L)); let i = 0; for (; i + 1 < n; i += 2) { K.push(`${L[i]}, ${L[i + 1]}`); A.step(`${L[i]} and ${L[i + 1]} wait until the rest is solved.`, A.list('list', L, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.stack('open calls', K.slice())); } let R = L.slice(i); A.step(R.length ? `${R[0]} is alone: return it.` : 'The end: return nothing.', A.list('solved rest', R), A.stack('open calls', K.slice())); for (i -= 2; i >= 0; i -= 2) { K.pop(); R = [L[i + 1], L[i], ...R]; A.step(`${L[i + 1]} points to ${L[i]}, and ${L[i]} to the solved rest.`, A.list('solved rest', R, { hl: { 0: 'ok', 1: 'ok' } }), A.stack('open calls', K.slice())); } A.step('Done.', A.list('Result', R));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
A.scenario('Four nodes', '1→2→3→4', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Iterative re-linking',
            idea='With a dummy head, repeatedly re-link the next two nodes in swapped order.',
            approach=r"""
**Dummy + pointer.** `prev` sits before a pair `a → b`. Re-link as `prev → b → a → (rest)` and move `prev` to `a`.

* Time: **O(n)** — each pair once.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class SwapNodesInPairs {
public:
    ListNode* swapPairs(ListNode* head) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* prev = dummy;
        while (prev->next != nullptr && prev->next->next != nullptr) {
            ListNode* a = prev->next;
            ListNode* b = a->next;
            a->next = b->next;
            b->next = a;
            prev->next = b;
            prev = a;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(vals) {
  const a = vals.slice();
  A.step('Swap the nodes two at a time.', A.list('list', a));
  for (let i = 0; i + 1 < a.length; i += 2) { [a[i], a[i + 1]] = [a[i + 1], a[i]]; A.step(`Re-link the pair so ${a[i]} comes before ${a[i + 1]}.`, A.list('list', a, { hl: { [i]: 'ok', [i + 1]: 'ok' } })); }
  A.step(a.length % 2 ? 'The last node has no partner and stays where it is.' : 'All pairs are swapped.', A.text('Result', a.join(' → '), 'ok'));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
