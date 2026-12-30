"""719. Find K-th Smallest Pair Distance"""

PROBLEM = dict(
    num=719,
    slug='find-k-th-smallest-pair-distance',
    title='Find K-th Smallest Pair Distance',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
The distance of a pair is `|nums[i] - nums[j]|`. Return the `k`-th smallest distance among all pairs `i < j`.

**Example**
```
[1,3,1], k = 1 → 0
[1,1,1], k = 2 → 0
[1,6,1], k = 3 → 5
```

**Constraints**
* `2 <= n <= 10^4`, values up to `10^6`
""",
    test=r"""
static KthSmallestPairDistance solution;

TEST(examples) {
    expectEqual(0, solution.smallestDistancePair({1, 3, 1}, 1));
    expectEqual(0, solution.smallestDistancePair({1, 1, 1}, 2));
    expectEqual(5, solution.smallestDistancePair({1, 6, 1}, 3));
    expectEqual(3, solution.smallestDistancePair({9, 1, 4, 12, 6}, 4));
}
""",
    versions=[
        dict(
            name='Count every distance',
            idea='Use one counter per possible distance.',
            approach=r"""
**Buckets.** Compute all distances and count them; then add up the counters until `k` is reached. Sorting the distances is not necessary, but all pairs have to be formed.

* Time: **O(n² + V)** — all pairs, then the counters.
* Space: **O(V)** — `V` is the range of values.
""",
            code=r"""
class KthSmallestPairDistance {
public:
    int smallestDistancePair(const std::vector<int>& nums, int k) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j < i; ++j) ++count[std::abs(nums[i] - nums[j])];
        int distance = 0;
        while (k > count[distance]) k -= count[distance++];
        return distance;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const n = a.length, c = new Array(Math.max(...a) - Math.min(...a) + 1).fill(0); A.step('Count all distances.', A.arr('nums', a), A.arr('count by distance', c)); for (let i = 1; i < n; i++) { const d = a.slice(0, i).map(x => Math.abs(x - a[i])); d.forEach(x => c[x]++); A.step(`${a[i]} with all before it: ${d.join(', ')}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('count by distance', c, { hl: Object.fromEntries(d.map(x => [x, 'ok'])) })); } let s = 0, d = 0; while (s + c[d] < k) s += c[d++]; A.step(`${s} pairs are closer than ${d}; with distance ${d} there are ${s + c[d]}, so number ${k} is among them.`, A.arr('count by distance', c, { hl: { [d]: 'ok' } })); A.step(`The distance is ${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Five numbers', 'k = 4', () => run([9, 1, 4, 12, 6], 4));
""",
        ),
        dict(
            name='Search the distance, count pairs',
            idea='For a limit, a sliding window counts the pairs that are at most this far apart.',
            approach=r"""
**Binary search on the answer.** Sort. For a limit and each right end, move the left end until the distance fits; all elements in between form valid pairs with the right end. The answer is the smallest limit with at least `k` pairs.

* Time: **O(n log n + n log V)** — `V` is the range of values.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class KthSmallestPairDistance {
public:
    int smallestDistancePair(std::vector<int> nums, int k) {
        std::sort(nums.begin(), nums.end());
        int lo = 0, hi = nums.back() - nums[0];
        while (lo < hi) {
            int limit = std::midpoint(lo, hi), pairs = 0;
            for (int l = 0, r = 1; r < std::ssize(nums); ++r) {
                while (nums[r] - nums[l] > limit) ++l;
                pairs += r - l;
            }
            if (pairs >= k) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let l = 0, h = a.at(-1) - a[0]; A.step('Sort the numbers.', A.arr('nums', a), A.vars({ k, low: l, high: h })); while (l < h) { const m = (l + h) >> 1, c = [0]; let q = 0, s = 0; for (let r = 1; r < a.length; r++) { while (a[r] - a[q] > m) q++; c[r] = r - q; s += r - q; } A.step(`Distance at most ${m}: ${s} pair${s === 1 ? '' : 's'}. ${s >= k ? 'Enough: try smaller.' : `Fewer than ${k}: go larger.`}`, A.arr('nums', a), A.arr('partners to the left', c, { hl: Object.fromEntries(c.map((x, i) => [i, x ? 'ok' : ''])) }), A.vars({ low: l, high: h })); if (s >= k) h = m; else l = m + 1; } A.step(`The distance is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Five numbers', 'k = 4', () => run([9, 1, 4, 12, 6], 4));
A.scenario('Largest distance', 'k = 3', () => run([1, 6, 1], 3));
""",
        ),
    ],
)
