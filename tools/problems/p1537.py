"""1537. Get the Maximum Score"""

PROBLEM = dict(
    num=1537,
    slug='get-the-maximum-score',
    title='Get the Maximum Score',
    diff='Hard',
    topic='Two Pointers',
    spec=r"""
`nums1` and `nums2` are strictly increasing. A path runs through one of them from left to right and may switch to the other array at a value that occurs in both. Return the largest sum of the visited values (common values count once), modulo `10^9 + 7`.

**Example**
```
[2,4,5,8,10], [4,6,8,9]      → 30   (2, 4, 6, 8, 10)
[1,3,5,7,9], [3,5,100]       → 109
[1,2,3,4,5], [6,7,8,9,10]    → 40
```

**Constraints**
* up to `10^5` values each
""",
    test=r"""
static MaximumPathScore solution;

TEST(examples) {
    expectEqual(30, solution.maxSum({2, 4, 5, 8, 10}, {4, 6, 8, 9}));
    expectEqual(109, solution.maxSum({1, 3, 5, 7, 9}, {3, 5, 100}));
    expectEqual(40, solution.maxSum({1, 2, 3, 4, 5}, {6, 7, 8, 9, 10}));
}
""",
    versions=[
        dict(
            name='Recursion from each position',
            idea='The best score from a position is its value plus the best continuation; at a common value, compare both arrays.',
            approach=r"""
**DP from the right.** `best1[i]` is the largest sum starting at `nums1[i]`. If the value also occurs in `nums2`, the path may go on in either array. A map finds the partner position. Processing the values from the largest to the smallest makes all later results available.

* Time: **O(m + n)** — each position once, with a hash lookup.
* Space: **O(m + n)** — two tables and the map.
""",
            code=r"""
class MaximumPathScore {
public:
    int maxSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int m = std::ssize(nums1), n = std::ssize(nums2);
        MyHashMap<int, int> place;
        for (int j = 0; j < n; ++j) place[nums2[j]] = j;
        std::vector<long long> a(m + 1);
        std::vector<long long> b(n + 1);
        int j = n - 1;
        for (int i = m - 1; i >= 0; --i) {
            std::optional<int> partner = place.get(nums1[i]);
            if (!partner.has_value()) {
                a[i] = nums1[i] + a[i + 1];
                continue;
            }
            for (; j > (*partner); --j) b[j] = nums2[j] + b[j + 1];
            a[i] = b[*partner] = nums1[i] + std::max(a[i + 1], b[(*partner) + 1]);
            j = (*partner) - 1;
        }
        for (; j >= 0; --j) b[j] = nums2[j] + b[j + 1];
        return static_cast<int>(std::max(a[0], b[0]) % 1'000'000'007);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(p, q) {
  const a = p.map(() => ''), b = q.map(() => ''), V = (x, y, h1 = {}, h2 = {}) => [A.arr('nums1', p, { hl: h1 }), A.arr('best from here', a, { hl: h1 }), A.arr('nums2', q, { hl: h2 }), A.arr('best from here ', b, { hl: h2 })]; A.step('Fill in the best sums from right to left.', ...V()); let j = q.length - 1; const g = (r, i) => r[i] || 0; for (let i = p.length - 1; i >= 0; i--) { const k = q.indexOf(p[i]); if (k < 0) { a[i] = p[i] + g(a, i + 1); A.step(`${p[i]} is only in nums1: ${a[i]}.`, ...V(0, 0, { [i]: 'cur' })); continue; } for (; j > k; j--) { b[j] = q[j] + g(b, j + 1); A.step(`${q[j]} is only in nums2: ${b[j]}.`, ...V(0, 0, {}, { [j]: 'cur' })); } a[i] = b[k] = p[i] + Math.max(g(a, i + 1), g(b, k + 1)); j = k - 1; A.step(`${p[i]} is in both: continue the better way, ${a[i]}.`, ...V(0, 0, { [i]: 'ok' }, { [k]: 'ok' })); } for (; j >= 0; j--) { b[j] = q[j] + g(b, j + 1); A.step(`${q[j]} is only in nums2: ${b[j]}.`, ...V(0, 0, {}, { [j]: 'cur' })); } A.step(`Largest score: ${Math.max(a[0], b[0])}.`, A.text('Result', Math.max(a[0], b[0]), 'ok'));
}
A.scenario('Two common values', 'switch at 4 and 8', () => run([2, 4, 5, 8, 10], [4, 6, 8, 9]));
""",
        ),
        dict(
            name='Best of the parts between common values',
            idea='Paths may only switch at common values, so take the larger partial sum between two of them.',
            approach=r"""
**Merge with two sums.** Always advance the pointer with the smaller value and add it to the sum of its array. When both values are equal, both paths can meet: set both sums to `max(sum1, sum2) + value`. At the end, take the larger sum. Reduce only the final result, because comparisons need the true values.

* Time: **O(m + n)** — each value once.
* Space: **O(1)**
""",
            code=r"""
class MaximumPathScore {
public:
    int maxSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        long long a = 0, b = 0;
        int i = 0, j = 0;
        while (i < std::ssize(nums1) || j < std::ssize(nums2)) {
            if (j == std::ssize(nums2) || (i < std::ssize(nums1) && nums1[i] < nums2[j])) a += nums1[i++];
            else if (i == std::ssize(nums1) || nums2[j] < nums1[i]) b += nums2[j++];
            else {
                a = b = std::max(a, b) + nums1[i++];
                ++j;
            }
        }
        return static_cast<int>(std::max(a, b) % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(p, q) {
  let a = 0, b = 0, i = 0, j = 0; A.step('Advance the pointer with the smaller value.', A.arr('nums1', p), A.arr('nums2', q)); while (i < p.length || j < q.length) { const h1 = {}, h2 = {}; let t; if (j === q.length || (i < p.length && p[i] < q[j])) { h1[i] = 'cur'; a += p[i]; t = `Take ${p[i++]} in nums1.`; } else if (i === p.length || q[j] < p[i]) { h2[j] = 'cur'; b += q[j]; t = `Take ${q[j++]} in nums2.`; } else { h1[i] = h2[j] = 'ok'; const m = Math.max(a, b); t = `${p[i]} is in both: max(${a}, ${b}) + ${p[i]} = ${m + p[i]} for both paths.`; a = b = m + p[i]; i++; j++; } A.step(t, A.arr('nums1', p, { hl: h1 }), A.arr('nums2', q, { hl: h2 }), A.vars({ sum1: a, sum2: b })); } A.step(`Largest score: ${Math.max(a, b)}.`, A.text('Result', Math.max(a, b), 'ok'));
}
A.scenario('Two common values', 'switch at 4 and 8', () => run([2, 4, 5, 8, 10], [4, 6, 8, 9]));
A.scenario('Large value at the end', 'switch at 3 and 5', () => run([1, 3, 5, 7, 9], [3, 5, 100]));
""",
        ),
    ],
)
