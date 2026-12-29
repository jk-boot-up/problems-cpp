"""703. Kth Largest Element in a Stream"""

PROBLEM = dict(
    num=703,
    slug='kth-largest-element-in-a-stream',
    title='Kth Largest Element in a Stream',
    diff='Easy',
    topic='Heap',
    spec=r"""
Implement `KthLargest(k, nums)` and `int add(val)`, which adds `val` to the stream and returns the current `k`-th largest element.

**Example**
```
KthLargest(3, [4,5,8,2]); add(3) → 4; add(5) → 5; add(10) → 5; add(9) → 8; add(4) → 8
```

**Constraints**
* `1 <= k <= 10^4`; at least `k` elements exist when `add` returns.
""",
    test=r"""
TEST(example) {
    KthLargestInStream s(3, {4, 5, 8, 2});
    expectEqual(4, s.add(3));
    expectEqual(5, s.add(5));
    expectEqual(5, s.add(10));
    expectEqual(8, s.add(9));
    expectEqual(8, s.add(4));
}
""",
    versions=[
        dict(
            name='Sorted list',
            idea='Insert each number at its place and read the k-th from the end.',
            approach=r"""
**Keep everything sorted.** The place is found by binary search, but inserting moves all larger numbers. All numbers are kept, although only the largest `k` matter.

* Time: **O(n)** — for `add`, because of moving; the start costs O(n log n) for sorting.
* Space: **O(n)** — all numbers.
""",
            code=r"""
class KthLargestInStream {
    int k;
    std::vector<int> sorted;

public:
    KthLargestInStream(int k, const std::vector<int>& nums) : k(k), sorted(nums) {
        std::sort(sorted.begin(), sorted.end());
    }

    int add(int val) {
        sorted.insert(std::lower_bound(sorted.begin(), sorted.end(), val), val);
        return sorted[sorted.size() - k];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(k, a, X) {
  const S = a.slice().sort((x, y) => x - y); A.step('Sort the first numbers.', A.arr('sorted', S)); for (const x of X) { let i = S.findIndex(y => y >= x); if (i < 0) i = S.length; S.splice(i, 0, x); A.step(`add ${x}: insert it at ${i}.`, A.arr('sorted', S, { hl: { [i]: 'cur' } })); const j = S.length - k; A.step(`Number ${k} from the end is ${S[j]}.`, A.arr('sorted', S, { hl: { [j]: 'ok' }, range: [j, S.length - 1] }), A.text('Returned', S[j], 'ok')); }
}
A.scenario('Third largest', 'start 4, 5, 8, 2', () => run(3, [4, 5, 8, 2], [3, 5, 10, 9, 4]));
""",
        ),
        dict(
            name='Min-heap of size k',
            idea='A min-heap of size k keeps the k largest scores; its top is the k-th largest.',
            approach=r"""
**Bounded heap.** Keep only the `k` largest values in a min-heap; after each add, pop while the size exceeds `k`. The top is the answer.

* Time: **O(log k)** — per add.
* Space: **O(k)** — the heap.
""",
            code=r"""
class KthLargestInStream {
    int k = 0;
    std::priority_queue<int, std::vector<int>, std::greater<>> heap;

public:
    KthLargestInStream(int k, const std::vector<int>& nums) : k(k) {
        for (int x : nums) add(x);
    }

    int add(int val) {
        heap.push(val);
        if (std::ssize(heap) > k) heap.pop();
        return heap.top();
    }
};
""",
            trace=r"""
A.scenario('k = 3', 'start [4,5,8,2] · add 3, 5, 10, 9, 4', () => {
  const k = 3, h = [];
  const add = v => { h.push(v); h.sort((a, b) => a - b); const drop = h.length > k ? h.shift() : null; return drop; };
  [4, 5, 8, 2].forEach(add);
  A.step(`Keep only the ${k} largest values. The smallest of them (the heap top) is the ${k}rd largest.`, A.arr('min-heap', h, { hl: { 0: 'alt' } }));
  for (const v of [3, 5, 10, 9, 4]) { const d = add(v); A.step(`add(${v})${d !== null ? `: ${d} is pushed out` : ''}. The answer is ${h[0]}.`, A.arr('min-heap', h, { hl: { 0: 'ok' } }), A.text('kth largest', h[0], 'ok')); }
});
""",
        ),
    ],
)
