"""23. Merge k Sorted Lists"""

PROBLEM = dict(
    num=23,
    slug='merge-k-sorted-lists',
    title='Merge k Sorted Lists',
    diff='Hard',
    topic='Divide & Conquer',
    spec=r"""
You are given an array of `k` linked lists, each sorted ascending. Merge them into one sorted linked list and return its head.

**Example**
```
Input:  [[1,4,5],[1,3,4],[2,6]]
Output: 1 → 1 → 2 → 3 → 4 → 4 → 5 → 6
```

**Constraints**
* `0 <= k <= 10^4`; total nodes `N <= 10^4`
""",
    test=r"""
static MergeKSortedLists solution;

TEST(three) {
    std::vector<ListNode*> lists = {ListNode::of({1, 4, 5}), ListNode::of({1, 3, 4}), ListNode::of({2, 6})};
    expectEqual({1, 1, 2, 3, 4, 4, 5, 6}, ListNode::toArray(solution.mergeKLists(lists)));
}

TEST(empty) {
    expectTrue(solution.mergeKLists({}) == nullptr);
    expectTrue(solution.mergeKLists({nullptr}) == nullptr);
}

TEST(many) {
    std::vector<ListNode*> lists(7);
    for (int i = 0; i < 7; ++i) lists[i] = ListNode::of({i, i + 7, i + 14});
    std::vector<int> expected(21);
    for (int i = 0; i < 21; ++i) expected[i] = i;
    expectEqual(expected, ListNode::toArray(solution.mergeKLists(lists)));
}
""",
    versions=[
        dict(
            name='Min-heap of list heads',
            idea='A priority queue always hands out the smallest current head among the k lists.',
            approach=r"""
**Priority queue.** Push every non-null head into a min-heap keyed by value. Pop the smallest, append it, and push its `next`.

* Time: **O(N log k)** — each of N nodes is pushed and popped from a heap of size k.
* Space: **O(k)** — the heap.
""",
            code=r"""
class MergeKSortedLists {
public:
    ListNode* mergeKLists(const std::vector<ListNode*>& lists) {
        auto heapOrder = [](ListNode* a, ListNode* b) { return a->val > b->val; };
        std::priority_queue<ListNode*, std::vector<ListNode*>, decltype(heapOrder)> heap(heapOrder);
        for (ListNode* l : lists)
            if (l != nullptr) heap.push(l);
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        while (!heap.empty()) {
            ListNode* n = heap.top();
            heap.pop();
            tail->next = n;
            tail = n;
            if (n->next != nullptr) heap.push(n->next);
        }
        return dummy->next;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(lists) {
  const idx = lists.map(() => 0), out = [];
  const heap = () => lists.map((l, i) => (idx[i] < l.length ? `${l[idx[i]]} (list ${i})` : null)).filter(Boolean).sort((a, b) => parseInt(a) - parseInt(b));
  A.step('Put the head of every list in a min-heap.', ...lists.map((l, i) => A.list(`list ${i}`, l)), A.arr('heap', heap()));
  while (true) {
    let best = -1; lists.forEach((l, i) => { if (idx[i] < l.length && (best < 0 || l[idx[i]] < lists[best][idx[best]])) best = i; });
    if (best < 0) break;
    out.push(lists[best][idx[best]]); idx[best]++;
    A.step(`Pop ${out[out.length - 1]} from list ${best} and push its successor${idx[best] < lists[best].length ? ` ${lists[best][idx[best]]}` : ' (none)'}.`, A.arr('heap', heap()), A.list('merged', out, { hl: { [out.length - 1]: 'ok' } }));
  }
}
A.scenario('Three lists', '[[1,4,5],[1,3,4],[2,6]]', () => run([[1, 4, 5], [1, 3, 4], [2, 6]]));
""",
        ),
        dict(
            name='Pairwise divide and conquer',
            idea='Merge the lists in pairs, round after round, like the upper levels of merge sort.',
            approach=r"""
**Merge in rounds.** In each round merge list `i` with list `i + step` for `step = 1, 2, 4, …`. Each round halves the number of lists,
and every node takes part in one merge per round.

* Time: **O(N log k)** — log k rounds, each touching all N nodes.
* Space: **O(1)** — nodes are re-linked in place.
""",
            code=r"""
class MergeKSortedLists {
public:
    ListNode* mergeKLists(const std::vector<ListNode*>& lists) {
        if (std::ssize(lists) == 0) return nullptr;
        std::vector<ListNode*> a = lists;
        for (int step = 1; step < std::ssize(a); step *= 2) {
            for (int i = 0; i + step < std::ssize(a); i += 2 * step) {
                a[i] = merge(a[i], a[i + step]);
            }
        }
        return a[0];
    }

private:
    static ListNode* merge(ListNode* x, ListNode* y) {
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        while (x != nullptr && y != nullptr) {
            if (x->val <= y->val) {
                tail->next = x;
                x = x->next;
            } else {
                tail->next = y;
                y = y->next;
            }
            tail = tail->next;
        }
        tail->next = x != nullptr ? x : y;
        return dummy->next;
    }
};
""",
            trace=r"""
function run(lists) {
  let a = lists.map(l => l.slice());
  const merge = (x, y) => { const m = []; let i = 0, j = 0; while (i < x.length && j < y.length) m.push(x[i] <= y[j] ? x[i++] : y[j++]); return m.concat(x.slice(i), y.slice(j)); };
  A.step(`${a.length} sorted lists. Merge them in pairs, round by round.`, ...a.map((l, i) => A.list(`list ${i}`, l)));
  for (let step = 1; step < a.length; step *= 2) {
    for (let i = 0; i + step < a.length; i += 2 * step) {
      const m = merge(a[i], a[i + step]);
      A.step(`Round with step ${step}: merge list ${i} and list ${i + step}.`, A.list(`list ${i}`, a[i], { hl: a[i].map((_, t) => [t, 'sel']) }), A.list(`list ${i + step}`, a[i + step], { hl: a[i + step].map((_, t) => [t, 'alt']) }), A.list('merged', m, { hl: m.map((_, t) => [t, 'ok']) }));
      a[i] = m; a[i + step] = [];
    }
  }
  A.step(`Done after ${Math.ceil(Math.log2(lists.length))} rounds.`, A.list('result', a[0], { hl: a[0].map((_, t) => [t, 'ok']) }));
}
A.scenario('Three lists', '[[1,4,5],[1,3,4],[2,6]]', () => run([[1, 4, 5], [1, 3, 4], [2, 6]]));
A.scenario('Four lists', '[[1,9],[2,5],[3,4],[0,8]]', () => run([[1, 9], [2, 5], [3, 4], [0, 8]]));
""",
        ),
    ],
)
