"""3026. Maximum Good Subarray Sum"""

PROBLEM = dict(
    num=3026,
    slug='maximum-good-subarray-sum',
    title='Maximum Good Subarray Sum',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
A subarray is good if its first and last element differ by exactly `k`. Return the largest sum of a good subarray, or 0 if there is none.

**Example**
```
[1,2,3,4,5,6], k = 1  → 11
[-1,3,2,4,5], k = 3   → 11
[-1,-2,-3,-4], k = 2  → -6
```

**Constraints**
* `2 <= nums.length <= 10^5`, `1 <= k <= 10^9`
""",
    test=r"""
static GoodSubarraySum solution;

TEST(examples) {
    expectEqual(11LL, solution.maximumSubarraySum({1, 2, 3, 4, 5, 6}, 1));
    expectEqual(11LL, solution.maximumSubarraySum({-1, 3, 2, 4, 5}, 3));
    expectEqual(-6LL, solution.maximumSubarraySum({-1, -2, -3, -4}, 2));
    expectEqual(0LL, solution.maximumSubarraySum({1, 5}, 1));
}
""",
    versions=[
        dict(
            name='All pairs of ends',
            idea='Extend from each start and check the last element.',
            approach=r"""
**Brute force.** Keep the running sum and test the difference at every end.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
""",
            code=r"""
class GoodSubarraySum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        long long best = LLONG_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (std::abs(static_cast<long long>(nums[i]) - nums[j]) == k) best = std::max(best, sum);
            }
        }
        return best == LLONG_MIN ? 0 : best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let b = null; A.step('Extend from every start.', A.arr('nums', a), A.vars({ k })); a.forEach((x, i) => { let s = 0; const h = { [i]: 'cur' }, t = []; for (let j = i; j < a.length; j++) { s += a[j]; if (Math.abs(x - a[j]) === k) { h[j] = 'ok'; t.push(`to ${a[j]}: ${s}`); b = b === null ? s : Math.max(b, s); } } A.step(`From ${x}: ${t.join(', ') || 'no fitting end'}.`, A.arr('nums', a, { hl: h }), A.vars({ best: b ?? '–' })); }); A.step(b === null ? 'There is no good subarray.' : `Largest sum: ${b}.`, A.text('Result', b ?? 0, b === null ? 'bad' : 'ok'));
}
A.scenario('Positive and negative', 'k = 3', () => run([-1, 3, 2, 4, 5], 3));
""",
        ),
        dict(
            name='Smallest prefix for each first value',
            idea='For the last element x, the first one must be x - k or x + k; take the one with the smallest prefix sum.',
            approach=r"""
**Hash map.** For each value, store the smallest prefix sum in front of one of its occurrences. The sum of a subarray is the prefix sum including the last element minus the one in front of the first. For every `x`, look up `x - k` and `x + k`, then store its own prefix.

* Time: **O(n)** — two lookups and one update per element.
* Space: **O(n)** — the map.
""",
            code=r"""
class GoodSubarraySum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<int, long long> before;  // first value -> smallest prefix sum in front of it
        long long sum = 0;
        std::optional<long long> best;
        for (int x : nums) {
            if (!before.putIfAbsent(x, sum)) before[x] = std::min(before[x], sum);
            sum += x;
            for (int first : {x - k, x + k}) {
                const long long* prefix = before.find(first);
                if (prefix != nullptr) best = std::max(best, std::optional(sum - *prefix));
            }
        }
        return best.value_or(0);
    }
};
""",
            trace=r"""
function run(a, k) {
  const M = {}; let s = 0, b = null; A.step('For each value, keep the smallest prefix sum in front of it.', A.arr('nums', a), A.vars({ k })); a.forEach((x, i) => { M[x] = M[x] === undefined ? s : Math.min(M[x], s); s += x; const t = [x - k, x + k].map(f => { if (M[f] === undefined) return `${f} not seen`; const v = s - M[f]; b = b === null ? v : Math.max(b, v); return `from ${f}: ${s} − ${M[f] < 0 ? `(${M[f]})` : M[f]} = ${v}`; }); A.step(`End at ${x}: ${t.join('; ')}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map('smallest prefix by first value', M, { hl: x }), A.vars({ 'prefix sum': s, best: b ?? '–' })); }); A.step(b === null ? 'There is no good subarray.' : `Largest sum: ${b}.`, A.text('Result', b ?? 0, b === null ? 'bad' : 'ok'));
}
A.scenario('Positive and negative', 'k = 3', () => run([-1, 3, 2, 4, 5], 3));
A.scenario('Better first element', 'k = 2', () => run([3, -4, 3, 6, 5], 2));
""",
        ),
    ],
)
