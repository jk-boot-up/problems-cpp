"""2270. Number of Ways to Split Array"""

PROBLEM = dict(
    num=2270,
    slug='number-of-ways-to-split-array',
    title='Number of Ways to Split Array',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
A split at index `i` (with `0 <= i < n - 1`) is valid if the sum of the first `i + 1` numbers is at least the sum of the remaining ones. Return the number of valid splits.

**Example**
```
[10,4,-8,7] → 2
[2,3,1,0]   → 2
```

**Constraints**
* `2 <= n <= 10^5`, numbers from `-10^5` to `10^5`
""",
    test=r"""
static WaysToSplit solution;

TEST(examples) {
    expectEqual(2, solution.waysToSplitArray({10, 4, -8, 7}));
    expectEqual(2, solution.waysToSplitArray({2, 3, 1, 0}));
    expectEqual(0, solution.waysToSplitArray({1, 2}));
}
""",
    versions=[
        dict(
            name='Add up both sides again',
            idea='Compute both sums from the beginning for each split.',
            approach=r"""
**Brute force.** Every split goes through the whole array.

* Time: **O(n²)** — `n - 1` splits with `n` additions.
* Space: **O(1)**
""",
            code=r"""
class WaysToSplit {
public:
    int waysToSplitArray(const std::vector<int>& nums) {
        int ways = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            long long difference = 0;
            for (int j = 0; j < std::ssize(nums); ++j) difference += j <= i ? nums[j] : -nums[j];
            if (difference >= 0) ++ways;
        }
        return ways;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let w = 0; const S = (x, y) => a.slice(x, y).reduce((p, q) => p + q, 0); A.step('Add up both sides for each split.', A.arr('nums', a)); for (let i = 0; i < a.length - 1; i++) { const l = S(0, i + 1), r = S(i + 1), o = l >= r; if (o) w++; A.step(`After index ${i}: ${l} and ${r}, ${o ? 'valid' : 'not valid'}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, j <= i ? 'ok' : 'alt'])) }), A.vars({ left: l, right: r, ways: w })); } A.step(`${w} valid split${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('With a negative number', '[10,4,-8,7]', () => run([10, 4, -8, 7]));
""",
        ),
        dict(
            name='Running left sum',
            idea='The right sum is the total minus the left sum.',
            approach=r"""
**Two sums.** Move one number after the other from the right side to the left and compare. The sums can exceed the range of `int`.

* Time: **O(n)** — two passes.
* Space: **O(1)**
""",
            code=r"""
class WaysToSplit {
public:
    int waysToSplitArray(const std::vector<int>& nums) {
        long long left = 0, right = 0;
        for (int x : nums) right += x;
        int ways = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            left += nums[i];
            right -= nums[i];
            if (left >= right) ++ways;
        }
        return ways;
    }
};
""",
            trace=r"""
function run(a) {
  let l = 0, r = a.reduce((x, y) => x + y), w = 0; A.step(`At first, everything is on the right: ${r}.`, A.arr('nums', a), A.vars({ left: l, right: r })); for (let i = 0; i < a.length - 1; i++) { l += a[i]; r -= a[i]; const o = l >= r; if (o) w++; A.step(`Split after index ${i}: ${l} and ${r}, ${o ? 'valid' : 'not valid'}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ left: l, right: r, ways: w })); } A.step(`${w} valid split${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('With a negative number', '[10,4,-8,7]', () => run([10, 4, -8, 7]));
A.scenario('Five numbers', '[2,3,1,0,4]', () => run([2, 3, 1, 0, 4]));
""",
        ),
    ],
)
