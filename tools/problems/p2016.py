"""2016. Maximum Difference Between Increasing Elements"""

PROBLEM = dict(
    num=2016,
    slug='maximum-difference-between-increasing-elements',
    title='Maximum Difference Between Increasing Elements',
    diff='Easy',
    topic='Array',
    spec=r"""
Return the largest `nums[j] - nums[i]` with `i < j` and `nums[i] < nums[j]`, or -1.

**Example**
```
[7,1,5,4]  → 4
[9,4,3,2]  → -1
[1,5,2,10] → 9
```

**Constraints**
* `2 <= nums.length <= 1000`
""",
    test=r"""
static MaximumIncrease solution;

TEST(examples) {
    expectEqual(4, solution.maximumDifference({7, 1, 5, 4}));
    expectEqual(-1, solution.maximumDifference({9, 4, 3, 2}));
    expectEqual(9, solution.maximumDifference({1, 5, 2, 10}));
    expectEqual(-1, solution.maximumDifference({3, 3}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Test each number with all later ones.',
            approach=r"""
**Brute force.** Sufficient for 1000 numbers.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class MaximumIncrease {
public:
    int maximumDifference(const std::vector<int>& nums) {
        int best = -1;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[j] > nums[i]) best = std::max(best, nums[j] - nums[i]);
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = -1; A.step('Compare each number with the later ones.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const d = a[j] - a[i]; if (d > 0) b = Math.max(b, d); A.step(d > 0 ? `${a[j]} − ${a[i]} = ${d}.` : `${a[j]} is not larger than ${a[i]}.`, A.arr('nums', a, { hl: { [i]: 'alt', [j]: d > 0 ? 'ok' : 'bad' } }), A.vars({ best: b })); } A.step(b < 0 ? 'The numbers never rise.' : `Largest difference: ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Minimum in the middle', '[7,1,5,4]', () => run([7, 1, 5, 4]));
""",
        ),
        dict(
            name='Remember the smallest so far',
            idea='The best partner for each number is the smallest one before it.',
            approach=r"""
**Running minimum.** If the current number is larger than the minimum, the difference is a candidate; otherwise the number becomes the new minimum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaximumIncrease {
public:
    int maximumDifference(const std::vector<int>& nums) {
        int min = nums[0], best = -1;
        for (int x : nums) {
            if (x > min) best = std::max(best, x - min);
            else min = x;
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let m = 0, b = -1; A.step('Remember the smallest number so far.', A.arr('nums', a, { hl: { 0: 'alt' } })); a.forEach((x, i) => { if (!i) return; const u = x > a[m]; if (u) b = Math.max(b, x - a[m]); else m = i; A.step(u ? `${x} − ${a[m]} = ${x - a[m]}.` : `${x} is the new minimum.`, A.arr('nums', a, { hl: { [m]: 'alt', ...(u ? { [i]: 'ok' } : {}) } }), A.vars({ minimum: a[m], best: b })); }); A.step(b < 0 ? 'The numbers never rise.' : `Largest difference: ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Minimum in the middle', '[7,1,5,4]', () => run([7, 1, 5, 4]));
A.scenario('Always falling', '[9,4,3,2]', () => run([9, 4, 3, 2]));
A.scenario('Rise at the end', '[3,8,2,5,11]', () => run([3, 8, 2, 5, 11]));
""",
        ),
    ],
)
