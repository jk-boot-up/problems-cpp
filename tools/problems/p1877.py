"""1877. Minimize Maximum Pair Sum in Array"""

PROBLEM = dict(
    num=1877,
    slug='minimize-maximum-pair-sum-in-array',
    title='Minimize Maximum Pair Sum in Array',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Divide the elements of `nums` (even length) into pairs so that the largest pair sum is as small as possible, and return it.

**Example**
```
[3,5,2,3]     → 7   ((3, 3), (5, 2))
[3,5,4,2,4,6] → 8
```

**Constraints**
* `2 <= n <= 10^5`, values up to `10^5`
""",
    test=r"""
static MinimizeMaxPairSum solution;

TEST(examples) {
    expectEqual(7, solution.minPairSum({3, 5, 2, 3}));
    expectEqual(8, solution.minPairSum({3, 5, 4, 2, 4, 6}));
    expectEqual(2, solution.minPairSum({1, 1}));
}
""",
    versions=[
        dict(
            name='Counting sort',
            idea='Count the values and match from both ends of the value range.',
            approach=r"""
**Pairs of values.** Two pointers move over the counters. Match as many pairs of the current values as possible, then move the pointer whose counter is used up.

* Time: **O(n + V)** — `V` is the largest value.
* Space: **O(V)** — the counters.
""",
            code=r"""
class MinimizeMaxPairSum {
public:
    int minPairSum(const std::vector<int>& nums) {
        int max = 0, worst = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        for (int x : nums) ++count[x];
        for (int lo = 0, hi = max; lo <= hi;) {
            if (count[lo] == 0) ++lo;
            else if (count[hi] == 0) --hi;
            else {
                worst = std::max(worst, lo + hi);
                int pairs = lo == hi ? count[lo] : std::min(count[lo], count[hi]);
                count[lo] -= pairs;
                if (lo != hi) count[hi] -= pairs;
            }
        }
        return worst;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const M = Math.max(...a), c = new Array(M + 1).fill(0); a.forEach(x => c[x]++); let w = 0, l = 0, h = M; A.step('Count each value.', A.arr('nums', a), A.arr('count', c)); while (l <= h) { if (!c[l]) { l++; continue; } if (!c[h]) { h--; continue; } const p = l === h ? c[l] / 2 : Math.min(c[l], c[h]); w = Math.max(w, l + h); A.step(`${p} pair${p > 1 ? 's' : ''} of ${l} and ${h}: sum ${l + h}.`, A.arr('count', c, { hl: { [l]: 'ok', [h]: 'ok' } }), A.vars({ largest: w })); if (l === h) c[l] = 0; else { c[l] -= p; c[h] -= p; } } A.step('All numbers are paired.', A.arr('count', c)); A.step(`Largest pair sum: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Six numbers', '[3,5,4,2,4,6]', () => run([3, 5, 4, 2, 4, 6]));
""",
        ),
        dict(
            name='Smallest with largest',
            idea='Sort and pair the ends; the largest number gets the smallest partner.',
            approach=r"""
**Exchange argument.** If the largest number were paired with something other than the smallest, swapping partners would not make the maximum larger. So pair from both ends of the sorted array.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MinimizeMaxPairSum {
public:
    int minPairSum(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int worst = 0;
        for (int i = 0, j = std::ssize(nums) - 1; i < j; ++i, --j) worst = std::max(worst, nums[i] + nums[j]);
        return worst;
    }
};
""",
            trace=r"""
function run(a) {
  A.step('The numbers.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); let w = 0; A.step('Sort them.', A.arr('nums', a)); const D = {}; for (let i = 0, j = a.length - 1; i < j; i++, j--) { w = Math.max(w, a[i] + a[j]); A.step(`Pair ${a[i]} with ${a[j]}: ${a[i] + a[j]}.`, A.arr('nums', a, { hl: { ...D, [i]: 'ok', [j]: 'ok' } }), A.vars({ largest: w })); D[i] = D[j] = 'sel'; } A.step(`Largest pair sum: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Six numbers', '[3,5,4,2,4,6]', () => run([3, 5, 4, 2, 4, 6]));
A.scenario('One large number', '[1,9,2,3]', () => run([1, 9, 2, 3]));
""",
        ),
    ],
)
