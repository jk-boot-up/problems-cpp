"""876. Middle of the Linked List"""

PROBLEM = dict(
    num=876,
    slug='middle-of-the-linked-list',
    title='Middle of the Linked List',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Return the middle node of a linked list; with two middle nodes, return the second.

**Example**
```
1→2→3→4→5 → node 3,   1→2→3→4→5→6 → node 4
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static MiddleOfLinkedList solution;

TEST(examples) {
    expectEqual({3, 4, 5}, ListNode::toArray(solution.middleNode(ListNode::of({1, 2, 3, 4, 5}))));
    expectEqual({4, 5, 6}, ListNode::toArray(solution.middleNode(ListNode::of({1, 2, 3, 4, 5, 6}))));
}
""",
    versions=[
        dict(
            name='Count first',
            idea='Count the nodes, then walk half of the way again.',
            approach=r"""
**Two passes.** The middle is at index `n / 2`; for an even length, this is the second middle node, as required.

* Time: **O(n)** — one and a half passes.
* Space: **O(1)**
""",
            code=r"""
class MiddleOfLinkedList {
public:
    ListNode* middleNode(ListNode* head) {
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        ListNode* middle = head;
        for (int i = 0; i < n / 2; ++i) middle = middle->next;
        return middle;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(L) {
  const n = L.length, m = n >> 1; A.step('Count the nodes first.', A.list('list', L)); L.forEach((x, i) => A.step(`Node ${x}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.vars({ count: i + 1 }))); A.step(`${n} nodes: walk ${m} steps from the front.`, A.list('list', L, { hl: { 0: 'cur' } })); for (let i = 1; i <= m; i++) A.step(`Step ${i}.`, A.list('list', L, { hl: { [i]: i === m ? 'ok' : 'cur' } })); A.step('Return the list from here on.', A.list('Result', L.slice(m)));
}
A.scenario('Even length', 'six nodes', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Odd length', 'five nodes', () => run([1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Slow and fast pointers',
            idea='Fast moves two steps for each step of slow; when fast reaches the end, slow is in the middle.',
            approach=r"""
**Tortoise and hare.** Move slow by 1 and fast by 2 while fast and fast.next exist.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two pointers.
""",
            code=r"""
class MiddleOfLinkedList {
public:
    ListNode* middleNode(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        return slow;
    }
};
""",
            trace=r"""
function run(v) {
  let s = 0, f = 0;
  A.step('slow takes one step while fast takes two.', A.list('list', v, { ptr: [[0, 'slow,fast']] }));
  while (f < v.length && f + 1 < v.length) { s++; f += 2; A.step(`slow → ${v[s]}, fast → ${f < v.length ? v[f] : 'null'}.`, A.list('list', v, { ptr: [[s, 'slow'], ...(f < v.length ? [[f, 'fast']] : [])] })); }
  A.step(`fast reached the end, so slow (${v[s]}) is the middle.`, A.list('list', v, { hl: { [s]: 'ok' } }), A.text('Result', v[s], 'ok'));
}
A.scenario('Even length', '1→2→3→4→5→6', () => run([1, 2, 3, 4, 5, 6]));
""",
        ),
    ],
)
