"""147. Insertion Sort List"""

PROBLEM = dict(
    num=147,
    slug='insertion-sort-list',
    title='Insertion Sort List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Sort a linked list using insertion sort and return its head.

**Example**
```
4 → 2 → 1 → 3 becomes 1 → 2 → 3 → 4,   -1 → 5 → 3 → 4 → 0 becomes -1 → 0 → 3 → 4 → 5
```

**Constraints**
* `1 <= n <= 5000`
""",
    test=r"""
static InsertionSortList solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4}, ListNode::toArray(solution.insertionSortList(ListNode::of({4, 2, 1, 3}))));
    expectEqual({-1, 0, 3, 4, 5}, ListNode::toArray(solution.insertionSortList(ListNode::of({-1, 5, 3, 4, 0}))));
}
""",
    versions=[
        dict(
            name='Sort the values in an array',
            idea='Copy the values, sort them by insertion and write them back.',
            approach=r"""
**Insertion sort with moves.** In an array, all larger values move one place to the right to make room. The list version avoids these moves and the copy.

* Time: **O(n²)** — up to `i` moves for the value at `i`.
* Space: **O(n)** — the values.
""",
            code=r"""
class InsertionSortList {
public:
    ListNode* insertionSortList(ListNode* head) {
        std::vector<int> values = ListNode::toArray(head);
        for (int i = 1; i < std::ssize(values); ++i) {
            int x = values[i], j = i;
            for (; j > 0 && values[j - 1] > x; --j) values[j] = values[j - 1];
            values[j] = x;
        }
        int i = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) node->val = values[i++];
        return head;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(L) {
  const a = L.slice(); A.step('Copy the values.', A.list('list', L), A.arr('values', a)); for (let i = 1; i < a.length; i++) { const x = a[i]; let j = i; while (j > 0 && a[j - 1] > x) { a[j] = a[j - 1]; j--; } a[j] = x; A.step(j === i ? `${x} is already in the correct place.` : `${x} moves to place ${j}; ${i - j} larger value${i - j > 1 ? 's move' : ' moves'} to the right.`, A.arr('values', a, { range: [0, i], hl: { [j]: 'ok' } })); } A.step('Write the values back.', A.list('Result', a));
}
A.scenario('Five values', '-1→5→3→4→0', () => run([-1, 5, 3, 4, 0]));
A.scenario('Decreasing', '4→3→2→1', () => run([4, 3, 2, 1]));
""",
        ),
        dict(
            name='Splice into a sorted list',
            idea='Take nodes one by one and splice each into its place in a growing sorted list.',
            approach=r"""
**Dummy-headed sorted list.** For each node, walk from the dummy to find the last node smaller than it and splice it in. (A small speed-up:
restart the walk only when the new value is smaller than the previous insertion point.)

* Time: **O(n²)** — each insertion may walk the whole sorted part.
* Space: **O(1)** — nodes are re-linked.
""",
            code=r"""
class InsertionSortList {
public:
    ListNode* insertionSortList(ListNode* head) {
        ListNode* dummy = new ListNode(0);
        ListNode* prev = dummy;
        for (ListNode* cur = head; cur != nullptr;) {
            ListNode* next = cur->next;
            if (prev->val >= cur->val || prev == dummy) prev = dummy;
            while (prev->next != nullptr && prev->next->val < cur->val) prev = prev->next;
            cur->next = prev->next;
            prev->next = cur;
            cur = next;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(vals) {
  const sorted = [];
  vals.forEach((v, i) => { let k = 0; while (k < sorted.length && sorted[k] < v) k++; sorted.splice(k, 0, v); A.step(`Take ${v} and splice it in at position ${k} of the sorted list.`, A.list('unsorted', vals.slice(i + 1)), A.list('sorted', sorted, { hl: { [k]: 'ok' } })); });
}
A.scenario('Five values', '-1 → 5 → 3 → 4 → 0', () => run([-1, 5, 3, 4, 0]));
""",
        ),
    ],
)
