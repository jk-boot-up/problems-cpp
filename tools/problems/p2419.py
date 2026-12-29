"""2419. Longest Subarray With Maximum Bitwise AND"""

PROBLEM = dict(
    num=2419,
    slug='longest-subarray-with-maximum-bitwise-and',
    title='Longest Subarray With Maximum Bitwise AND',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Look at the subarrays whose bitwise AND is as large as possible. Return the length of the longest one.

**Example**
```
[1,2,3,3,2,2] → 2
[1,2,3,4]     → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static LongestMaximumAnd solution;

TEST(examples) {
    expectEqual(2, solution.longestSubarray({1, 2, 3, 3, 2, 2}));
    expectEqual(1, solution.longestSubarray({1, 2, 3, 4}));
    expectEqual(3, solution.longestSubarray({5, 5, 1, 5, 5, 5}));
    expectEqual(1, solution.longestSubarray({2, 2, 2, 3}));
}
""",
    versions=[
        dict(
            name='AND of all subarrays',
            idea='Compute the AND while extending from every start.',
            approach=r"""
**Straight from the text.** Keep the largest AND and the length of its longest subarray.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
""",
            code=r"""
class LongestMaximumAnd {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int max = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int and_ = nums[i];
            for (int j = i; j < std::ssize(nums); ++j) {
                and_ &= nums[j];
                if (and_ > max) {
                    max = and_;
                    best = 0;
                }
                if (and_ == max) best = std::max(best, j - i + 1);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let m = 0, b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, i) => { let v = a[i]; const R = a.map((x, j) => (j < i ? '' : (v &= x))); R.forEach((x, j) => { if (x === '') return; if (x > m) { m = x; b = 0; } if (x === m) b = Math.max(b, j - i + 1); }); A.step(`From index ${i}: the AND falls from ${a[i]} to ${R.at(-1)}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('AND up to here', R, { hl: Object.fromEntries(R.map((x, j) => [j, x === m ? 'ok' : ''])) }), A.vars({ 'largest AND': m, length: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Run in the middle', '[1,2,3,3,2,2]', () => run([1, 2, 3, 3, 2, 2]));
""",
        ),
        dict(
            name='Longest run of the maximum',
            idea='An AND is never larger than its smallest operand, so only runs of the maximum reach it.',
            approach=r"""
**Hidden simple problem.** The largest possible AND is the maximum itself. It is reached exactly if all elements of the subarray are the maximum. Find the longest run; when a larger number appears, start again.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class LongestMaximumAnd {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int max = 0, run = 0, best = 0;
        for (int x : nums) {
            if (x > max) {
                max = x;
                run = best = 0;
            }
            run = x == max ? run + 1 : 0;
            best = std::max(best, run);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let m = 0, r = 0, b = 0; A.step('Look for the longest run of the maximum.', A.arr('nums', a)); a.forEach((x, i) => { const n = x > m; if (n) { m = x; r = b = 0; } r = x === m ? r + 1 : 0; b = Math.max(b, r); A.step(n ? `${x} is a new maximum: start again.` : x === m ? `${x} again: run of ${r}.` : `${x} is smaller: the run ends.`, A.arr('nums', a, { range: [i - r + 1, i], hl: { [i]: x === m ? 'ok' : 'bad' } }), A.vars({ maximum: m, run: r, best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Run in the middle', '[1,2,3,3,2,2]', () => run([1, 2, 3, 3, 2, 2]));
A.scenario('Two runs', '[2,2,2,5,1,5,5]', () => run([2, 2, 2, 5, 1, 5, 5]));
""",
        ),
    ],
)
