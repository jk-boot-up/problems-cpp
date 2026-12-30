"""410. Split Array Largest Sum"""

PROBLEM = dict(
    num=410,
    slug='split-array-largest-sum',
    title='Split Array Largest Sum',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
Split `nums` into `k` non-empty contiguous subarrays so that the **largest** subarray sum is as small as possible. Return that sum.

**Example**
```
nums = [7,2,5,10,8], k = 2 → 18   ([7,2,5] and [10,8])
nums = [1,2,3,4,5],  k = 2 → 9
nums = [1,4,4],      k = 3 → 4
```

**Constraints**
* `1 <= nums.length <= 1000`, `0 <= nums[i] <= 10^6`, `1 <= k <= min(50, nums.length)`
""",
    test=r"""
static SplitArrayLargestSum solution;

TEST(examples) {
    expectEqual(18, solution.splitArray({7, 2, 5, 10, 8}, 2));
    expectEqual(9, solution.splitArray({1, 2, 3, 4, 5}, 2));
    expectEqual(4, solution.splitArray({1, 4, 4}, 3));
    expectEqual(0, solution.splitArray({0}, 1));
    expectEqual(32, solution.splitArray({7, 2, 5, 10, 8}, 1));
    expectEqual(10, solution.splitArray({7, 2, 5, 10, 8}, 5));
}
""",
    versions=[
        dict(
            name='DP over prefixes and pieces',
            idea='best[j][i] = the best largest sum for the first i numbers in j pieces, trying every position for the last cut.',
            approach=r"""
**DP.** With prefix sums, `best[j][i] = min over p < i of max(best[j-1][p], sum(p..i-1))`. The answer is `best[k][n]`.

* Time: **O(k · n²)** — `k · n` states, each trying `n` cut positions.
* Space: **O(k · n)** — the table.
""",
            code=r"""
class SplitArrayLargestSum {
public:
    int splitArray(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<long long> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + nums[i];
        std::vector<std::vector<long long>> best(k + 1, std::vector<long long>(n + 1, LLONG_MAX));
        best[0][0] = 0;
        for (int j = 1; j <= k; ++j)
            for (int i = 1; i <= n; ++i)
                for (int p = j - 1; p < i; ++p)
                    if (best[j - 1][p] != LLONG_MAX)
                        best[j][i] = std::min(best[j][i], std::max(best[j - 1][p], prefix[i] - prefix[p]));
        return static_cast<int>(best[k][n]);
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(nums, k) {
  const n = nums.length, pre = [0]; nums.forEach(v => pre.push(pre[pre.length - 1] + v));
  const INF = Infinity, best = Array.from({ length: k + 1 }, () => new Array(n + 1).fill(INF)); best[0][0] = 0;
  const show = () => best.map(r => r.map(v => (v === INF ? '∞' : v)));
  A.step('best[j][i]: smallest possible largest sum for the first i numbers cut into j pieces.', A.arr('nums', nums), A.grid('best', show()));
  for (let j = 1; j <= k; j++) {
    for (let i = 1; i <= n; i++) for (let p = j - 1; p < i; p++) if (best[j - 1][p] !== INF) best[j][i] = Math.min(best[j][i], Math.max(best[j - 1][p], pre[i] - pre[p]));
    A.step(`Row j = ${j} filled: every split of each prefix into ${j} piece${j > 1 ? 's' : ''}.`, A.grid('best', show(), { hl: Object.fromEntries(Array.from({ length: n + 1 }, (_, i) => [`${j},${i}`, 'cur'])) }));
  }
  A.step(`best[${k}][${n}] = ${best[k][n]}.`, A.grid('best', show(), { hl: { [`${k},${n}`]: 'ok' } }), A.text('Result', best[k][n], 'ok'));
}
A.scenario('Example', '[7,2,5,10,8], k = 2', () => run([7, 2, 5, 10, 8], 2));
""",
        ),
        dict(
            name='Binary search on the cap',
            idea='Binary search on the answer: can the array be cut into at most k pieces whose sums stay below a cap?',
            approach=r"""
**Feasibility is monotone.** For a cap `c`, greedily extend the current piece until the next number would exceed `c`, then start a new
piece. If that needs at most `k` pieces, any larger cap works too. Binary search `c` between `max(nums)` (each number must fit) and
`sum(nums)` (one piece). Fewer than `k` pieces is fine, since pieces can always be split further.

* Time: **O(n log S)** — `S` is the sum; each check is linear.
* Space: **O(1)**.
""",
            code=r"""
class SplitArrayLargestSum {
public:
    int splitArray(const std::vector<int>& nums, int k) {
        long long lo = 0, hi = 0;
        for (int v : nums) {
            lo = std::max<long long>(lo, v);
            hi += v;
        }
        while (lo < hi) {
            long long cap = std::midpoint(lo, hi);
            if (pieces(nums, cap) <= k) hi = cap;
            else lo = cap + 1;
        }
        return static_cast<int>(lo);
    }

private:
    int pieces(const std::vector<int>& nums, long long cap) {
        int count = 1;
        long long sum = 0;
        for (int v : nums) {
            if (sum + v > cap) {
                ++count;
                sum = 0;
            }
            sum += v;
        }
        return count;
    }
};
""",
            trace=r"""
function run(nums, k) {
  let lo = Math.max(...nums), hi = nums.reduce((a, b) => a + b, 0);
  A.step(`The answer is at least the biggest number (${lo}) and at most the total (${hi}). Binary search on that cap.`, A.arr('nums', nums), A.vars({ k, lo, hi }));
  while (lo < hi) {
    const cap = Math.floor((lo + hi) / 2), cut = []; let sum = 0, cnt = 1;
    nums.forEach((v, i) => { if (sum + v > cap) { cnt++; sum = 0; cut.push(i); } sum += v; });
    const hl = {}; let g = 0; nums.forEach((_, i) => { if (cut.includes(i)) g++; hl[i] = g % 2 ? 'alt' : 'cur'; });
    A.step(`Cap ${cap}: greedy pieces need ${cnt}. ${cnt <= k ? `That is ≤ ${k}, so try a smaller cap.` : `More than ${k}, so the cap must grow.`}`, A.arr('nums', nums, { hl }), A.vars({ lo, hi, cap, pieces: cnt }));
    if (cnt <= k) hi = cap; else lo = cap + 1;
  }
  A.step(`lo = hi = ${lo}: the smallest possible largest sum.`, A.text('Result', lo, 'ok'));
}
A.scenario('Example', '[7,2,5,10,8], k = 2', () => run([7, 2, 5, 10, 8], 2));
""",
        ),
    ],
)
