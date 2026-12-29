"""203. Remove Linked List Elements"""

PROBLEM = dict(
    num=203,
    slug='remove-linked-list-elements',
    title='Remove Linked List Elements',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Remove all nodes with the value `val` from a linked list and return the new head.

**Example**
```
[1,2,6,3,4,5,6], val = 6 → [1,2,3,4,5]
[7,7,7,7], val = 7       → []
```

**Constraints**
* up to `10^4` nodes
""",
    test=r"""
static RemoveListElements solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4, 5}, ListNode::toArray(solution.removeElements(ListNode::of({1, 2, 6, 3, 4, 5, 6}), 6)));
    expectTrue(solution.removeElements(nullptr, 1) == nullptr);
    expectTrue(solution.removeElements(ListNode::of({7, 7, 7, 7}), 7) == nullptr);
    expectEqual({2}, ListNode::toArray(solution.removeElements(ListNode::of({1, 2}), 1)));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Clean the rest first, then decide about the head.',
            approach=r"""
**One node per call.** The result for the list is the cleaned rest, with the head in front unless it has the value.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class RemoveListElements {
public:
    ListNode* removeElements(ListNode* head, int val) {
        if (head == nullptr) return nullptr;
        head->next = removeElements(head->next, val);
        return head->val == val ? head->next : head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, v) {
  A.step('Go to the end, then decide on the way back.', A.list('list', a)); let r = []; for (let i = a.length - 1; i >= 0; i--) { const d = a[i] === v; if (!d) r = [a[i], ...r]; A.step(d ? `${a[i]} is removed.` : `${a[i]} goes in front of the rest.`, A.list('list', a, { hl: { [i]: d ? 'bad' : 'cur' } }), A.list('cleaned', r)); } A.step('The head is reached.', A.list('Result', r));
}
A.scenario('Inside and at the end', 'val = 6', () => run([1, 2, 6, 3, 6], 6));
""",
        ),
        dict(
            name='Dummy node',
            idea='A dummy node in front makes removing the head the same as removing any other node.',
            approach=r"""
**Look one node ahead.** Stay on the last node that is kept. If the next node has the value, link past it and check again; otherwise move forward. The dummy node before the head means there is always such a node.

* Time: **O(n)** — every node once.
* Space: **O(1)**
""",
            code=r"""
class RemoveListElements {
public:
    ListNode* removeElements(ListNode* head, int val) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* at = dummy; at->next != nullptr;) {
            if (at->next->val == val) at->next = at->next->next;
            else at = at->next;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(a, v) {
  const L = ['dummy', ...a]; let i = 0; A.step('Put a dummy node before the head.', A.list('list', L, { hl: { 0: 'cur' } })); while (i < L.length - 1) { if (L[i + 1] === v) { A.step(`The next node is ${v}: link past it.`, A.list('list', L, { hl: { [i]: 'cur', [i + 1]: 'bad' } })); L.splice(i + 1, 1); } else { i++; A.step(`Keep ${L[i]} and move on.`, A.list('list', L, { hl: { [i]: 'cur' } })); } } A.step('Return the list after the dummy.', A.list('Result', L.slice(1)));
}
A.scenario('Inside and at the end', 'val = 6', () => run([1, 2, 6, 3, 6], 6));
A.scenario('At the head', 'val = 7', () => run([7, 7, 1, 7], 7));
""",
        ),
    ],
)
