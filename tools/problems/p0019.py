"""19. Remove Nth Node From End of List"""

PROBLEM = dict(
    num=19,
    slug='remove-nth-node-from-end-of-list',
    title='Remove Nth Node From End of List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Remove the `n`-th node from the **end** of the list and return its head.

**Example 1**
```
Input:  head = 1 → 2 → 3 → 4 → 5, n = 2
Output: 1 → 2 → 3 → 5
```

**Example 2**
```
Input:  head = 1, n = 1
Output: (empty)
```

**Constraints**
* `1 <= sz <= 30`; `1 <= n <= sz`

**Follow-up:** one pass.
""",
    test=r"""
static RemoveNthFromEnd solution;

TEST(middle) {
    expectEqual({1, 2, 3, 5}, ListNode::toArray(solution.removeNthFromEnd(ListNode::of({1, 2, 3, 4, 5}), 2)));
}

TEST(onlyNode) { expectTrue(solution.removeNthFromEnd(ListNode::of({1}), 1) == nullptr); }

TEST(head) { expectEqual({2}, ListNode::toArray(solution.removeNthFromEnd(ListNode::of({1, 2}), 2))); }
""",
    versions=[
        dict(
            name='Count length, then remove',
            idea='First count the nodes, then walk to position length − n.',
            approach=r"""
**Two passes.** Count the length `L`. The node to remove is at index `L - n`; walk `L - n` steps from a dummy and unlink the next node.

* Time: **O(L)** — two passes.
* Space: **O(1)** — a counter and a pointer.
""",
            code=r"""
class RemoveNthFromEnd {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int length = 0;
        for (ListNode* p = head; p != nullptr; p = p->next) ++length;
        ListNode* dummy = new ListNode(0, head);
        ListNode* prev = dummy;
        for (int i = 0; i < length - n; ++i) prev = prev->next;
        prev->next = prev->next->next;
        return dummy->next;
    }
};
""",
            tc='n',
            trace=r"""
function run(vals, n) {
  const L = vals.length;
  vals.forEach((_, i) => A.step(`Pass 1: count node ${i + 1}.`, A.list('list', vals, { ptr: [[i, 'p']], hl: { [i]: 'cur' } }), A.vars({ length: i + 1 })));
  A.step(`Pass 2: the target is at index ${L} − ${n} = ${L - n}. Walk there and unlink it.`, A.list('list', vals, { hl: { [L - n]: 'bad' } }));
  const out = vals.filter((_, i) => i !== L - n);
  A.step(`Result: ${out.join(' → ') || '(empty)'}. Two passes instead of one.`, A.list('list', out));
}
A.scenario('Remove 2nd from end', '1→2→3→4→5, n = 2', () => run([1, 2, 3, 4, 5], 2));
""",
        ),
        dict(
            name='One pass, gap of n',
            idea='Send a lead pointer n steps ahead; when it falls off the end, the trailing pointer sits just before the target.',
            approach=r"""
**Two pointers with a gap.** Start `fast` and `slow` at a dummy node. Move `fast` `n + 1` steps. Then move both until `fast` is
`nullptr`: `slow` is now just before the node to delete, so set `slow->next = slow->next->next`.

* Time: **O(L)** — one pass over the list.
* Space: **O(1)** — two pointers.
""",
            code=r"""
class RemoveNthFromEnd {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* fast = dummy;
        ListNode* slow = dummy;
        for (int i = 0; i <= n; ++i) fast = fast->next;
        while (fast != nullptr) {
            fast = fast->next;
            slow = slow->next;
        }
        slow->next = slow->next->next;
        return dummy->next;
    }
};
""",
            trace=r"""
function run(vals, n) {
  const a = ['D', ...vals]; // index 0 is the dummy
  let fast = 0, slow = 0;
  A.step(`A dummy node D sits before the head. Move fast ${n + 1} steps ahead of slow.`, A.list('list', a, { ptr: [[0, 'slow,fast']], hl: { 0: 'dim' } }));
  for (let i = 0; i <= n; i++) fast++;
  A.step(`fast is now ${n + 1} nodes ahead${fast >= a.length ? ', already past the end' : ''}.`, A.list('list', a, { ptr: [[slow, 'slow'], ...(fast < a.length ? [[fast, 'fast']] : [])], hl: { 0: 'dim' } }));
  while (fast < a.length) { fast++; slow++; A.step('Move both pointers one step; the gap stays the same.', A.list('list', a, { ptr: [[slow, 'slow'], ...(fast < a.length ? [[fast, 'fast']] : [])], hl: { 0: 'dim' } })); }
  A.step(`fast fell off the end, so slow is right before the ${n}th node from the end: ${a[slow + 1]}. Unlink it.`, A.list('list', a, { ptr: [[slow, 'slow']], hl: { 0: 'dim', [slow + 1]: 'bad' } }));
  a.splice(slow + 1, 1);
  A.step(`Result: ${a.slice(1).join(' → ') || '(empty)'}.`, A.list('list', a.slice(1), { hl: a.slice(1).map((_, i) => [i, 'ok']) }));
}
A.scenario('Remove 2nd from end', '1→2→3→4→5, n = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('Edge: remove the head', '1→2, n = 2', () => run([1, 2], 2));
""",
        ),
    ],
)
