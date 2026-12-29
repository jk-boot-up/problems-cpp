"""148. Sort List"""

PROBLEM = dict(
    num=148,
    slug='sort-list',
    title='Sort List',
    diff='Medium',
    topic='Divide & Conquer',
    spec=r"""
Sort a linked list in ascending order and return its head.

**Example**
```
Input:  4 → 2 → 1 → 3
Output: 1 → 2 → 3 → 4
```

**Constraints**
* `0 <= n <= 5 * 10^4`; `-10^5 <= Node.val <= 10^5`

**Follow-up:** O(n log n) time and O(1) memory.
""",
    test=r"""
static SortList solution;

TEST(four) { expectEqual({1, 2, 3, 4}, ListNode::toArray(solution.sortList(ListNode::of({4, 2, 1, 3})))); }

TEST(withNegatives) {
    expectEqual({-1, 0, 3, 4, 5}, ListNode::toArray(solution.sortList(ListNode::of({-1, 5, 3, 4, 0}))));
}

TEST(empty) { expectTrue(solution.sortList(nullptr) == nullptr); }

TEST(random) {
    Random rnd(7);
    std::vector<int> values(1000);
    for (int& v : values) v = rnd.nextInt(-100, 100);
    std::vector<int> expected = values;
    std::sort(expected.begin(), expected.end());
    expectEqual(expected, ListNode::toArray(solution.sortList(ListNode::of(values))));
}
""",
    versions=[
        dict(
            name='Top-down merge sort',
            idea='Split at the middle with slow and fast pointers, sort both halves recursively, then merge them.',
            approach=r"""
**Recursive merge sort.** Find the middle with slow/fast pointers, cut the list, sort each half, merge.

* Time: **O(n log n)** — log n levels of linear merging.
* Space: **O(log n)** — the recursion stack.
""",
            code=r"""
class SortList {
public:
    ListNode* sortList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;
        ListNode* slow = head;
        ListNode* fast = head->next;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* right = slow->next;
        slow->next = nullptr;
        return merge(sortList(head), sortList(right));
    }

private:
    static ListNode* merge(ListNode* a, ListNode* b) {
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        while (a != nullptr && b != nullptr) {
            if (a->val <= b->val) {
                tail->next = a;
                a = a->next;
            } else {
                tail->next = b;
                b = b->next;
            }
            tail = tail->next;
        }
        tail->next = a != nullptr ? a : b;
        return dummy->next;
    }
};
""",
            tc='nlogn',
            sc='log',
            trace=r"""
function run(vals) {
  const sort = (a, depth) => {
    if (a.length <= 1) return a;
    const mid = Math.ceil(a.length / 2), L = a.slice(0, mid), R = a.slice(mid);
    A.step(`${'  '.repeat(depth)}Split [${a}] into [${L}] and [${R}].`, A.list('left half', L), A.list('right half', R), A.vars({ depth }));
    const sl = sort(L, depth + 1), sr = sort(R, depth + 1), m = [];
    let x = 0, y = 0; while (x < sl.length && y < sr.length) m.push(sl[x] <= sr[y] ? sl[x++] : sr[y++]); m.push(...sl.slice(x), ...sr.slice(y));
    A.step(`Merge [${sl}] and [${sr}] into [${m}].`, A.list('merged', m, { hl: m.map((_, i) => [i, 'ok']) }), A.vars({ depth }));
    return m;
  };
  sort(vals, 0);
}
A.scenario('Four values', '4→2→1→3', () => run([4, 2, 1, 3]));
""",
        ),
        dict(
            name='Bottom-up merge sort (O(1) space)',
            idea='Merge sort without recursion: merge runs of size 1, 2, 4, … across the whole list.',
            approach=r"""
**Bottom-up merge sort.** For `size = 1, 2, 4, …` while `size < length`: walk the list, cut off two runs of `size` nodes, merge them, and
attach the result to the tail of the rebuilt list. No recursion, so the extra memory is constant.

* Time: **O(n log n)** — log n rounds, each a linear pass.
* Space: **O(1)** — only a few pointers.
""",
            code=r"""
class SortList {
public:
    ListNode* sortList(ListNode* head) {
        int length = 0;
        for (ListNode* p = head; p != nullptr; p = p->next) ++length;
        ListNode* dummy = new ListNode(0, head);
        for (int size = 1; size < length; size <<= 1) {
            ListNode* tail = dummy;
            ListNode* cur = dummy->next;
            while (cur != nullptr) {
                ListNode* left = cur;
                ListNode* right = split(left, size);
                cur = split(right, size);
                tail = merge(left, right, tail);
            }
        }
        return dummy->next;
    }

private:
    /** Cuts the list after size nodes and returns the head of the rest. */
    static ListNode* split(ListNode* head, int size) {
        for (int i = 1; head != nullptr && i < size; ++i) head = head->next;
        if (head == nullptr) return nullptr;
        ListNode* rest = head->next;
        head->next = nullptr;
        return rest;
    }

    /** Merges a and b after tail and returns the new tail. */
    static ListNode* merge(ListNode* a, ListNode* b, ListNode* tail) {
        while (a != nullptr && b != nullptr) {
            if (a->val <= b->val) {
                tail->next = a;
                a = a->next;
            } else {
                tail->next = b;
                b = b->next;
            }
            tail = tail->next;
        }
        tail->next = a != nullptr ? a : b;
        while (tail->next != nullptr) tail = tail->next;
        return tail;
    }
};
""",
            trace=r"""
function run(vals) {
  let a = vals.slice();
  A.step('Bottom-up merge sort: merge runs of size 1, then 2, then 4, until one run covers the whole list.', A.list('list', a));
  for (let size = 1; size < a.length; size *= 2) {
    const out = [];
    for (let i = 0; i < a.length; i += 2 * size) {
      const L = a.slice(i, i + size), R = a.slice(i + size, i + 2 * size), m = [];
      let x = 0, y = 0; while (x < L.length && y < R.length) m.push(L[x] <= R[y] ? L[x++] : R[y++]); m.push(...L.slice(x), ...R.slice(y));
      out.push(...m);
      A.step(`Size ${size}: merge [${L}] with [${R.length ? R : '∅'}] into [${m}].`, A.list('list', out.concat(a.slice(i + 2 * size)), { hl: [...Array(m.length).keys()].map(t => [i + t, 'ok']) }), A.vars({ runSize: size }));
    }
    a = out;
  }
  A.step('One sorted run remains. Only pointers were rearranged: no recursion and no extra list.', A.list('sorted', a, { hl: a.map((_, i) => [i, 'ok']) }));
}
A.scenario('Six values', '5→2→4→6→1→3', () => run([5, 2, 4, 6, 1, 3]));
""",
        ),
    ],
)
