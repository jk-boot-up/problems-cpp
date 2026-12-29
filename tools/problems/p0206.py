"""206. Reverse Linked List"""

PROBLEM = dict(
    num=206,
    slug='reverse-linked-list',
    title='Reverse Linked List',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Reverse a singly linked list and return the new head.

**Example**
```
1 → 2 → 3 → 4 → 5   becomes   5 → 4 → 3 → 2 → 1
```

**Constraints**
* `0 <= n <= 5000`

**Follow-up:** do it both iteratively and recursively.
""",
    test=r"""
static ReverseLinkedList solution;

TEST(five) { expectEqual({5, 4, 3, 2, 1}, ListNode::toArray(solution.reverseList(ListNode::of({1, 2, 3, 4, 5})))); }

TEST(emptyAndSingle) {
    expectTrue(solution.reverseList(nullptr) == nullptr);
    expectEqual({1}, ListNode::toArray(solution.reverseList(ListNode::of({1}))));
}
""",
    versions=[
        dict(
            name='Recursive',
            idea='Reverse the rest of the list, then hook the current node onto its end.',
            approach=r"""
**Recursion.** `reverse(head)`: reverse `head->next`, then `head->next->next = head` and `head->next = nullptr`.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — the recursion stack.
""",
            code=r"""
class ReverseLinkedList {
public:
    ListNode* reverseList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;
        ListNode* newHead = reverseList(head->next);
        head->next->next = head;
        head->next = nullptr;
        return newHead;
    }
};
""",
            sc='n',
            trace=r"""
function run(vals) {
  const calls = [];
  const rec = i => { calls.push(`reverse(${vals[i]})`); A.step(`Call reverse starting at ${vals[i]}.`, A.stack('calls', calls)); if (i === vals.length - 1) { calls.pop(); A.step(`${vals[i]} is the last node: it is the new head.`, A.stack('calls', calls)); return [vals[i]]; } const r = rec(i + 1); r.push(vals[i]); calls.pop(); A.step(`Hook ${vals[i]} onto the end of the reversed rest.`, A.list('reversed so far', r, { hl: { [r.length - 1]: 'ok' } }), A.stack('calls', calls)); return r; };
  rec(0);
}
A.scenario('Four nodes', '1→2→3→4', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Iterative pointer reversal',
            idea='Walk the list once, turning each next pointer around to point at the previous node.',
            approach=r"""
**Three pointers.** Keep `prev` (already reversed part) and `cur`. Save `cur->next`, point `cur->next` at `prev`, then move both forward.

* Time: **O(n)** — each node once.
* Space: **O(1)** — three pointers.
""",
            code=r"""
class ReverseLinkedList {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode* prev = nullptr;
        ListNode* cur = head;
        while (cur != nullptr) {
            ListNode* next = cur->next;
            cur->next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }
};
""",
            trace=r"""
function run(vals) {
  const done = [], rest = vals.slice();
  A.step('prev is the reversed part (empty at first); cur walks the rest. Each step turns one arrow around.', A.list('reversed (prev)', done), A.list('remaining (cur)', rest));
  while (rest.length) {
    const v = rest.shift(); done.unshift(v);
    A.step(`Point ${v}'s next at ${done[1] ?? 'null'}; ${v} becomes the new head of the reversed part.`, A.list('reversed (prev)', done, { hl: { 0: 'ok' } }), A.list('remaining (cur)', rest, { hl: { 0: 'cur' } }));
  }
  A.step(`Reversed: ${done.join(' → ')}.`, A.text('Result', done.join(' → '), 'ok'));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
