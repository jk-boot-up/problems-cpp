"""373. Find K Pairs with Smallest Sums"""

PROBLEM = dict(
    num=373,
    slug='find-k-pairs-with-smallest-sums',
    title='Find K Pairs with Smallest Sums',
    diff='Medium',
    topic='Heap',
    spec=r"""
Given two sorted arrays `nums1` and `nums2` and an integer `k`, return the `k` pairs `[u, v]` (u from nums1, v from nums2) with the
smallest sums.

**Example**
```
Input:  nums1 = [1,7,11], nums2 = [2,4,6], k = 3
Output: [[1,2],[1,4],[1,6]]
```

**Constraints**
* `1 <= nums1.length, nums2.length <= 10^5`; `1 <= k <= 10^4`; `k <= nums1.length * nums2.length`
""",
    test=r"""
static KSmallestPairs solution;

TEST(example1) { expectEqual({{1, 2}, {1, 4}, {1, 6}}, solution.kSmallestPairs({1, 7, 11}, {2, 4, 6}, 3)); }

TEST(sumsOnly) {
    std::vector<int> sums;
    for (const std::vector<int>& pair : solution.kSmallestPairs({1, 1, 2}, {1, 2, 3}, 2))
        sums.push_back(pair[0] + pair[1]);
    expectEqual({2, 2}, sums);
}

TEST(allPairs) { expectEqual(4, std::ssize(solution.kSmallestPairs({1, 2}, {3, 4}, 4))); }
""",
    versions=[
        dict(
            name='Sort all pairs',
            idea='Build every pair, sort by sum, and take the first k.',
            approach=r"""
**Brute force.** Only the first `k` numbers of each array can be part of the result, which limits the pairs a little. The sort keeps the order of pairs with equal sums.

* Time: **O(m · n · log(m · n))** — sorting all pairs.
* Space: **O(m · n)** — all pairs.
""",
            code=r"""
class KSmallestPairs {
public:
    std::vector<std::vector<int>> kSmallestPairs(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        std::vector<std::vector<int>> pairs;
        for (int i = 0; i < std::min(k, static_cast<int>(nums1.size())); ++i)
            for (int j = 0; j < std::min(k, static_cast<int>(nums2.size())); ++j) pairs.push_back({nums1[i], nums2[j]});
        std::stable_sort(pairs.begin(), pairs.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] + a[1] < b[0] + b[1];
        });
        return std::vector<std::vector<int>>(pairs.begin(),
                                             pairs.begin() + std::min(k, static_cast<int>(pairs.size())));
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(a, b, k) {
  const P = []; A.step('Build all pairs.', A.arr('nums1', a), A.arr('nums2', b)); const W = p => `${p[0]}+${p[1]}=${p[0] + p[1]}`; a.slice(0, k).forEach((x, i) => { b.slice(0, k).forEach(y => P.push([x, y])); A.step(`All pairs with ${x}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('nums2', b), A.arr('pairs', P.map(W), { noIdx: true })); }); P.sort((p, q) => p[0] + p[1] - q[0] - q[1]); A.step('Sort them by sum.', A.arr('pairs', P.map(W), { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'ok'])) })); A.step(`Take the first ${k}.`, A.arr('Result', P.slice(0, k).map(p => `[${p}]`), { noIdx: true }));
}
A.scenario('Three pairs', '[1,7,11] and [2,4,6]', () => run([1, 7, 11], [2, 4, 6], 3));
A.scenario('Five pairs', '[1,2,4] and [1,3,5]', () => run([1, 2, 4], [1, 3, 5], 5));
""",
        ),
        dict(
            name='Min-heap over row heads',
            idea='Treat each nums1[i] as a sorted row of pairs; a heap merges the rows, always expanding the smallest pair.',
            approach=r"""
**K-way merge.** Row `i` is the pairs `(nums1[i], nums2[0..])`, already sorted by sum. Seed a min-heap with `(i, 0)` for the first
`min(k, n1)` rows. Pop the smallest, record it, and push `(i, j + 1)` from the same row.

* Time: **O(k log k)** — k pops and pushes on a heap of size at most k.
* Space: **O(k)** — the heap (plus the output).
""",
            code=r"""
class KSmallestPairs {
public:
    std::vector<std::vector<int>> kSmallestPairs(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        auto heapOrder = [&](const std::vector<int>& a, const std::vector<int>& b) {
            return nums1[a[0]] + nums2[a[1]] > nums1[b[0]] + nums2[b[1]];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        for (int i = 0; i < std::min(k, static_cast<int>(nums1.size())); ++i) heap.push({i, 0});
        std::vector<std::vector<int>> out;
        while (std::ssize(out) < k && !heap.empty()) {
            std::vector<int> p = heap.top();
            heap.pop();
            out.push_back({nums1[p[0]], nums2[p[1]]});
            if (p[1] + 1 < std::ssize(nums2)) heap.push({p[0], p[1] + 1});
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b, k) {
  const grid = a.map(x => b.map(y => x + y)), heap = [], out = [], done = {};
  for (let i = 0; i < Math.min(k, a.length); i++) heap.push([i, 0]);
  const view = (msg, cur) => A.step(msg, A.grid('sums (rows: nums1, columns: nums2)', grid, { hl: Object.entries(done).concat(heap.map(([i, j]) => [`${i},${j}`, 'sel'])).concat(cur ? [[cur, 'cur']] : []) }), A.arr('heap', heap.slice().sort((p, q) => grid[p[0]][p[1]] - grid[q[0]][q[1]]).map(([i, j]) => `${a[i]}+${b[j]}`)), A.arr('result', out));
  view('Each row is sorted. The heap starts with the first pair of every row (blue).');
  while (out.length < k && heap.length) {
    heap.sort((p, q) => grid[p[0]][p[1]] - grid[q[0]][q[1]]);
    const [i, j] = heap.shift(); out.push(`[${a[i]},${b[j]}]`); done[`${i},${j}`] = 'ok';
    if (j + 1 < b.length) heap.push([i, j + 1]);
    view(`Pop the smallest sum ${a[i]} + ${b[j]} = ${grid[i][j]}. Push the next pair in its row.`, `${i},${j}`);
  }
}
A.scenario('k = 3', 'nums1 = [1,7,11], nums2 = [2,4,6]', () => run([1, 7, 11], [2, 4, 6], 3));
A.scenario('k = 5', 'nums1 = [1,2,4], nums2 = [1,3,5]', () => run([1, 2, 4], [1, 3, 5], 5));
""",
        ),
    ],
)
