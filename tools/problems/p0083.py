"""83. Remove Duplicates from Sorted List"""

PROBLEM = dict(
    num=83,
    slug='remove-duplicates-from-sorted-list',
    title='Remove Duplicates from Sorted List',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Given the head of a sorted linked list, delete duplicates so that each value appears once.

**Example**
```
[1,1,2]     → [1,2]
[1,1,2,3,3] → [1,2,3]
```

**Constraints**
* up to 300 nodes
""",
    test=r"""
static DeduplicateSortedList solution;

TEST(examples) {
    expectEqual({1, 2}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 1, 2}))));
    expectEqual({1, 2, 3}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 1, 2, 3, 3}))));
    expectEqual({4}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({4, 4, 4}))));
    expectTrue(solution.deleteDuplicates(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Clean the rest of the list first, then drop the head if it repeats.',
            approach=r"""
**Trust the rest.** After the recursive call, the list behind the head has no duplicates. If its first value equals the head's, the head is not needed.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class DeduplicateSortedList {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;
        head->next = deleteDuplicates(head->next);
        return head->val == head->next->val ? head->next : head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  A.step('Go to the end, then work backwards.', A.list('list', a)); let r = [a.at(-1)]; A.step('The last node alone has no duplicates.', A.list('cleaned rest', r, { hl: { 0: 'ok' } })); for (let i = a.length - 2; i >= 0; i--) { const d = a[i] === r[0]; if (!d) r = [a[i], ...r]; A.step(d ? `${a[i]} is already first in the rest: drop this node.` : `${a[i]} is new: put it in front.`, A.list('list', a, { hl: { [i]: d ? 'bad' : 'cur' } }), A.list('cleaned rest', r, { hl: { 0: 'ok' } })); } A.step('The head is reached.', A.list('Result', r));
}
A.scenario('Two pairs', '[1,1,2,3,3]', () => run([1, 1, 2, 3, 3]));
""",
        ),
        dict(
            name='Skip equal neighbours',
            idea='In a sorted list equal values are neighbours, so unlink the next node while it repeats the current one.',
            approach=r"""
**One pointer.** Stay on the current node. If the next node has the same value, link past it; only otherwise move on. Not moving after a deletion handles three or more copies.

* Time: **O(n)** — every node once.
* Space: **O(1)**
""",
            code=r"""
class DeduplicateSortedList {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        for (ListNode* at = head; at != nullptr && at->next != nullptr;) {
            if (at->next->val == at->val) at->next = at->next->next;
            else at = at->next;
        }
        return head;
    }
};
""",
            trace=r"""
function run(a) {
  const L = a.slice(); let i = 0; A.step('Start at the head.', A.list('list', L, { hl: { 0: 'cur' } })); while (i < L.length - 1) { if (L[i + 1] === L[i]) { A.step(`The next value is ${L[i]} again: link past it.`, A.list('list', L, { hl: { [i]: 'cur', [i + 1]: 'bad' } })); L.splice(i + 1, 1); } else { A.step(`${L[i + 1]} is new: move on.`, A.list('list', L, { hl: { [i]: 'sel', [i + 1]: 'cur' } })); i++; } } A.step('The end is reached.', A.list('Result', L));
}
A.scenario('Two pairs', '[1,1,2,3,3]', () => run([1, 1, 2, 3, 3]));
A.scenario('Three copies', '[1,1,1,2]', () => run([1, 1, 1, 2]));
""",
        ),
    ],
)
