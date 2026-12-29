"""82. Remove Duplicates from Sorted List II"""

PROBLEM = dict(
    num=82,
    slug='remove-duplicates-from-sorted-list-ii',
    title='Remove Duplicates from Sorted List II',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Given the head of a **sorted** linked list, delete every node whose value appears more than once, leaving only values that were
distinct in the original list. Return the sorted result.

**Example 1**
```
Input:  1 → 2 → 3 → 3 → 4 → 4 → 5
Output: 1 → 2 → 5
```

**Example 2**
```
Input:  1 → 1 → 1 → 2 → 3
Output: 2 → 3
```

**Constraints**
* `0 <= n <= 300`; sorted ascending.
""",
    test=r"""
static RemoveDuplicatesListII solution;

TEST(middleRuns) {
    expectEqual({1, 2, 5}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 2, 3, 3, 4, 4, 5}))));
}

TEST(runAtHead) { expectEqual({2, 3}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 1, 1, 2, 3})))); }

TEST(allDuplicates) { expectTrue(solution.deleteDuplicates(ListNode::of({1, 1})) == nullptr); }
""",
    versions=[
        dict(
            name='Count first',
            idea='Count each value, then build a list of those that occur once.',
            approach=r"""
**Two passes with a map.** The first pass counts, the second keeps only nodes with count 1. The sorted order is not needed.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the counters.
""",
            code=r"""
class RemoveDuplicatesListII {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        MyHashMap<int, int> count;
        for (ListNode* node = head; node != nullptr; node = node->next) ++count[node->val];
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        for (ListNode* node = head; node != nullptr; node = node->next) {
            if (count.at(node->val) > 1) continue;
            tail->next = node;
            tail = node;
        }
        tail->next = nullptr;
        return dummy->next;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  const C = new Map(), O = []; A.step('First count the values.', A.list('list', L)); L.forEach((x, i) => { C.set(x, (C.get(x) || 0) + 1); A.step(`${x}: ${C.get(x)}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.hashTable('count', C, { hl: x })); }); L.forEach((x, i) => { const o = C.get(x) === 1; if (o) O.push(x); A.step(o ? `${x} occurs once: keep it.` : `${x} occurs ${C.get(x)} times: skip it.`, A.list('list', L, { hl: { [i]: o ? 'ok' : 'bad' } }), A.list('result', O)); }); A.step('Done.', A.list('Result', O));
}
A.scenario('Repeats in the middle', '1→2→3→3→4→4→5', () => run([1, 2, 3, 3, 4, 4, 5]));
A.scenario('Repeats at the start', '1→1→1→2→3', () => run([1, 1, 1, 2, 3]));
""",
        ),
        dict(
            name='Skip whole runs',
            idea='When a value repeats, skip the whole run; otherwise keep the node.',
            approach=r"""
**Dummy + prev.** `prev` is the last kept node. If `cur` starts a run (`cur->next->val == cur->val`), advance past the whole run and set
`prev->next` to the node after it. Otherwise keep `cur`: `prev = cur`.

* Time: **O(n)** — each node is visited once.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class RemoveDuplicatesListII {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* prev = dummy;
        ListNode* cur = head;
        while (cur != nullptr) {
            if (cur->next != nullptr && cur->next->val == cur->val) {
                int dup = cur->val;
                while (cur != nullptr && cur->val == dup) cur = cur->next;
                prev->next = cur;
            } else {
                prev = cur;
                cur = cur->next;
            }
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(a) {
  const keep = []; const hl = [];
  A.step('Walk the sorted list. A value that repeats is removed entirely, run and all.', A.list('list', a));
  for (let i = 0; i < a.length;) {
    if (i + 1 < a.length && a[i + 1] === a[i]) {
      let j = i; while (j < a.length && a[j] === a[i]) { hl.push([j, 'bad']); j++; }
      A.step(`${a[i]} repeats ${j - i} times. Skip the whole run; prev now links past it.`, A.list('list', a, { hl: hl.slice(), ptr: [[i, 'run start']] }), A.list('kept', keep));
      i = j;
    } else { keep.push(a[i]); hl.push([i, 'ok']); A.step(`${a[i]} appears once. Keep it.`, A.list('list', a, { hl: hl.slice(), ptr: [[i, 'cur']] }), A.list('kept', keep, { hl: { [keep.length - 1]: 'ok' } })); i++; }
  }
  A.step(`Result: ${keep.join(' → ') || '(empty)'}.`, A.list('kept', keep));
}
A.scenario('Runs in the middle', '1→2→3→3→4→4→5', () => run([1, 2, 3, 3, 4, 4, 5]));
A.scenario('Run at the head', '1→1→1→2→3', () => run([1, 1, 1, 2, 3]));
""",
        ),
    ],
)
