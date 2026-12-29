"""2095. Delete the Middle Node of a Linked List"""

PROBLEM = dict(
    num=2095,
    slug='delete-the-middle-node-of-a-linked-list',
    title='Delete the Middle Node of a Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Delete the middle node (index `⌊n/2⌋`, 0-based) of a linked list and return the head.

**Example**
```
1→3→4→7→1→2→6 becomes 1→3→4→1→2→6,   1→2→3→4 becomes 1→2→4,   2→1 becomes 2
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static DeleteMiddleNode solution;

TEST(examples) {
    expectEqual({1, 3, 4, 1, 2, 6}, ListNode::toArray(solution.deleteMiddle(ListNode::of({1, 3, 4, 7, 1, 2, 6}))));
    expectEqual({1, 2, 4}, ListNode::toArray(solution.deleteMiddle(ListNode::of({1, 2, 3, 4}))));
    expectEqual({2}, ListNode::toArray(solution.deleteMiddle(ListNode::of({2, 1}))));
    expectTrue(solution.deleteMiddle(ListNode::of({1})) == nullptr);
}
""",
    versions=[
        dict(
            name='Count first',
            idea='Count the nodes and walk to the one before the middle.',
            approach=r"""
**Two passes.** The middle is at index `n / 2`, so `n / 2 - 1` steps lead to its predecessor. A list with one node becomes empty.

* Time: **O(n)** — one and a half passes.
* Space: **O(1)**
""",
            code=r"""
class DeleteMiddleNode {
public:
    ListNode* deleteMiddle(ListNode* head) {
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        if (n == 1) return nullptr;
        ListNode* before = head;
        for (int i = 1; i < n / 2; ++i) before = before->next;
        before->next = before->next->next;
        return head;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(L) {
  const n = L.length, m = n >> 1; A.step('Count the nodes.', A.list('list', L)); A.step(`${n} nodes: the middle is at index ${m}.`, A.list('list', L, { hl: { [m]: 'bad' } })); for (let i = 0; i < m; i++) A.step(i ? `Step ${i}.` : 'Begin at the head.', A.list('list', L, { hl: { [i]: i === m - 1 ? 'ok' : 'cur', [m]: 'bad' } })); A.step(`${L[m - 1]} now points ${m + 1 < n ? `to ${L[m + 1]}` : 'to nothing'}.`, A.list('Result', L.filter((_, i) => i !== m)));
}
A.scenario('Seven nodes', '1→3→4→7→1→2→6', () => run([1, 3, 4, 7, 1, 2, 6]));
A.scenario('Two nodes', '2→1', () => run([2, 1]));
""",
        ),
        dict(
            name='Slow and fast pointers',
            idea='Start fast one step ahead so slow stops just before the middle, then unlink it.',
            approach=r"""
**Offset pointers.** With one node, return null. Otherwise start `slow = head`, `fast = head->next->next`; advance slow by 1 and fast by 2.
When fast runs out, `slow->next` is the middle: skip it.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two pointers.
""",
            code=r"""
class DeleteMiddleNode {
public:
    ListNode* deleteMiddle(ListNode* head) {
        if (head->next == nullptr) return nullptr;
        ListNode* slow = head;
        ListNode* fast = head->next->next;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        slow->next = slow->next->next;
        return head;
    }
};
""",
            trace=r"""
function run(v) {
  let slow = 0, fast = 2;
  A.step('slow starts at the head and fast two nodes ahead, so slow stops just before the middle.', A.list('list', v, { ptr: [[slow, 'slow'], ...(fast < v.length ? [[fast, 'fast']] : [])] }));
  while (fast < v.length && fast + 1 < v.length) { slow++; fast += 2; A.step('slow moves 1, fast moves 2.', A.list('list', v, { ptr: [[slow, 'slow'], ...(fast < v.length ? [[fast, 'fast']] : [])] })); }
  A.step(`slow.next = ${v[slow + 1]} is the middle node. Unlink it.`, A.list('list', v, { ptr: [[slow, 'slow']], hl: { [slow + 1]: 'bad' } }));
  const out = v.filter((_, i) => i !== slow + 1);
  A.step(`Result: ${out.join(' → ')}.`, A.list('list', out));
}
A.scenario('Seven nodes', '1→3→4→7→1→2→6', () => run([1, 3, 4, 7, 1, 2, 6]));
""",
        ),
    ],
)
