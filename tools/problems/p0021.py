"""21. Merge Two Sorted Lists"""

PROBLEM = dict(
    num=21,
    slug='merge-two-sorted-lists',
    title='Merge Two Sorted Lists',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Merge two sorted linked lists `list1` and `list2` into one sorted list by splicing their nodes together. Return its head.

**Example 1**
```
Input:  list1 = 1 → 2 → 4, list2 = 1 → 3 → 4
Output: 1 → 1 → 2 → 3 → 4 → 4
```

**Example 2**
```
Input:  list1 = null, list2 = 0
Output: 0
```

**Constraints**
* `0..50` nodes per list; `-100 <= Node.val <= 100`; both sorted non-decreasing.
""",
    test=r"""
static MergeTwoSortedLists solution;

TEST(interleaved) {
    expectEqual({1, 1, 2, 3, 4, 4},
                ListNode::toArray(solution.mergeTwoLists(ListNode::of({1, 2, 4}), ListNode::of({1, 3, 4}))));
}

TEST(bothEmpty) { expectTrue(solution.mergeTwoLists(nullptr, nullptr) == nullptr); }

TEST(oneEmpty) { expectEqual({0}, ListNode::toArray(solution.mergeTwoLists(nullptr, ListNode::of({0})))); }
""",
    versions=[
        dict(
            name='Recursive',
            idea='The smaller head comes first; its next is the merge of everything that remains.',
            approach=r"""
**Recursion.** If either list is empty, return the other. Otherwise the smaller head wins and its `next` becomes
`mergeTwoLists(winner->next, other)`.

* Time: **O(m + n)** — one call per node.
* Space: **O(m + n)** — the recursion depth.
""",
            code=r"""
class MergeTwoSortedLists {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        if (list1 == nullptr) return list2;
        if (list2 == nullptr) return list1;
        if (list1->val <= list2->val) {
            list1->next = mergeTwoLists(list1->next, list2);
            return list1;
        }
        list2->next = mergeTwoLists(list1, list2->next);
        return list2;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, b) {
  const calls = [];
  function rec(i, j) {
    calls.push(`merge(${a.slice(i).join('→') || '∅'}, ${b.slice(j).join('→') || '∅'})`);
    A.step(`Call ${calls[calls.length - 1]}.`, A.stack('call stack', calls));
    if (i >= a.length || j >= b.length) { const r = i >= a.length ? b.slice(j) : a.slice(i); calls.pop(); A.step(`One list is empty, so return the other: ${r.join('→') || '∅'}.`, A.stack('call stack', calls)); return r; }
    const fromA = a[i] <= b[j], rest = fromA ? rec(i + 1, j) : rec(i, j + 1), r = [fromA ? a[i] : b[j], ...rest];
    calls.pop();
    A.step(`${fromA ? a[i] : b[j]} is the smaller head; put it in front of the merged rest: ${r.join('→')}.`, A.stack('call stack', calls), A.list('result so far', r, { hl: { 0: 'ok' } }));
    return r;
  }
  rec(0, 0);
}
A.scenario('Interleaved', 'list1 = 1→2→4, list2 = 1→3→4', () => run([1, 2, 4], [1, 3, 4]));
""",
        ),
        dict(
            name='Iterative with dummy head',
            idea='Repeatedly take the smaller head and attach it to the tail of the merged list.',
            approach=r"""
**Dummy head + tail pointer.** While both lists have nodes, attach the smaller head to `tail` and advance it. Attach whatever remains.

* Time: **O(m + n)** — each node is attached once.
* Space: **O(1)** — nodes are re-linked, not copied.
""",
            code=r"""
class MergeTwoSortedLists {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        while (list1 != nullptr && list2 != nullptr) {
            if (list1->val <= list2->val) {
                tail->next = list1;
                list1 = list1->next;
            } else {
                tail->next = list2;
                list2 = list2->next;
            }
            tail = tail->next;
        }
        tail->next = list1 != nullptr ? list1 : list2;
        return dummy->next;
    }
};
""",
            trace=r"""
function run(a, b) {
  let i = 0, j = 0; const out = [];
  A.step('Compare the two heads and attach the smaller one to the merged list.', A.list('list1', a, { ptr: [[0, 'p1']] }), A.list('list2', b, { ptr: [[0, 'p2']] }), A.list('merged', out));
  while (i < a.length && j < b.length) {
    const fromA = a[i] <= b[j];
    out.push(fromA ? a[i] : b[j]);
    A.step(`${a[i]} vs ${b[j]}: attach ${fromA ? a[i] + ' from list1' : b[j] + ' from list2'}.`, A.list('list1', a, { ptr: [[i, 'p1']], hl: a.map((_, k) => [k, k < i ? 'dim' : k === i && fromA ? 'ok' : '']) }), A.list('list2', b, { ptr: [[j, 'p2']], hl: b.map((_, k) => [k, k < j ? 'dim' : k === j && !fromA ? 'ok' : '']) }), A.list('merged', out, { hl: { [out.length - 1]: 'ok' } }));
    if (fromA) i++; else j++;
  }
  const rest = i < a.length ? a.slice(i) : b.slice(j);
  out.push(...rest);
  A.step(rest.length ? `One list is empty. Attach the rest of the other (${rest.join(', ')}) in one step.` : 'Both lists are used up.', A.list('merged', out, { hl: out.map((_, k) => [k, k >= out.length - rest.length ? 'sel' : 'ok']) }));
}
A.scenario('Interleaved', 'list1 = 1→2→4, list2 = 1→3→4', () => run([1, 2, 4], [1, 3, 4]));
A.scenario('Long tail', 'list1 = 5, list2 = 1→2→3→6', () => run([5], [1, 2, 3, 6]));
""",
        ),
    ],
)
