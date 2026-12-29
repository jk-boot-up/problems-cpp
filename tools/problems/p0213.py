"""213. House Robber II"""

PROBLEM = dict(
    num=213,
    slug='house-robber-ii',
    title='House Robber II',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Same as House Robber, but the houses are arranged in a **circle**: the first and last houses are neighbours. Return the maximum amount.

**Example**
```
[2,3,2] → 3,   [1,2,3,1] → 4,   [1,2,3] → 3
```

**Constraints**
* `1 <= nums.length <= 100`
""",
    test=r"""
static HouseRobberII solution;

TEST(examples) {
    expectEqual(3, solution.rob({2, 3, 2}));
    expectEqual(4, solution.rob({1, 2, 3, 1}));
    expectEqual(3, solution.rob({1, 2, 3}));
    expectEqual(5, solution.rob({5}));
}
""",
    versions=[
        dict(
            name='Recursion for both rows',
            idea='Leave out one end, then decide for each house whether to rob it.',
            approach=r"""
**Direct translation.** The first and the last house are neighbours, so one of them stays untouched. Solve the row without the last and the row without the first house. In a row, the best is either robbing this house and skipping the next one, or going on.

* Time: **O(2ⁿ)** — two calls per house.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class HouseRobberII {
public:
    int rob(const std::vector<int>& nums) {
        if (std::ssize(nums) == 1) return nums[0];
        return std::max(best(nums, 0, static_cast<int>(nums.size()) - 1), best(nums, 1, static_cast<int>(nums.size())));
    }

private:
    int best(const std::vector<int>& nums, int from, int end) {
        if (from >= end) return 0;
        return std::max(nums[from] + best(nums, from + 2, end), best(nums, from + 1, end));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length; let calls = 0; A.step('First and last house are neighbours: leave one of them out.', A.arr('nums', a)); const R = []; for (const [f, e] of [[0, n - 1], [1, n]]) { A.step(`The row from ${f} to ${e - 1}.`, A.arr('nums', a, { range: [f, e - 1] })); const g = i => { calls++; if (i >= e) return [0, []]; const [x, P] = g(i + 2), [y, Q] = g(i + 1), t = a[i] + x >= y, r = t ? [a[i] + x, [i, ...P]] : [y, Q]; A.step(`From house ${i}: rob it for ${a[i]} + ${x}, or skip it for ${y}. Best ${r[0]}.`, A.arr('nums', a, { range: [f, e - 1], hl: { ...Object.fromEntries(r[1].map(k => [k, 'ok'])), ...(t ? {} : { [i]: 'bad' }) } }), A.vars({ calls })); return r; }; R.push(g(f)[0]); } A.step(`The larger of ${R[0]} and ${R[1]}.`, A.text('Result', Math.max(...R), 'ok'));
}
A.scenario('Four houses', '[1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('Both ends are attractive', '[2,3,2]', () => run([2, 3, 2]));
""",
        ),
        dict(
            name='Two linear passes',
            idea="The houses form a circle, so the first and last can't both be robbed: solve the line twice, without each end.",
            approach=r"""
**Break the circle.** Either the first house is skipped (rob from `1..n-1`) or the last is (rob from `0..n-2`). Run the linear
House Robber on both ranges and take the larger. A single house is a special case.

* Time: **O(n)** — two linear passes.
* Space: **O(1)** — two variables per pass.
""",
            code=r"""
class HouseRobberII {
public:
    int rob(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        if (n == 1) return nums[0];
        return std::max(robLine(nums, 0, n - 2), robLine(nums, 1, n - 1));
    }

private:
    static int robLine(const std::vector<int>& nums, int lo, int hi) {
        int prev2 = 0, prev1 = 0;
        for (int i = lo; i <= hi; ++i) {
            int cur = std::max(prev1, prev2 + nums[i]);
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
};
""",
            trace=r"""
function run(a) {
  const line = (lo, hi) => { let p2 = 0, p1 = 0; for (let i = lo; i <= hi; i++) { const c = Math.max(p1, p2 + a[i]); p2 = p1; p1 = c; } return p1; };
  A.step('In a circle the first and last houses are neighbours. So either skip the first house or skip the last one.', A.arr('houses', a, { hl: { 0: 'alt', [a.length - 1]: 'alt' } }));
  const x = line(0, a.length - 2);
  A.step(`Without the last house, the linear robber gets ${x}.`, A.arr('houses', a, { range: [0, a.length - 2] }), A.vars({ withoutLast: x }));
  const y = line(1, a.length - 1);
  A.step(`Without the first house, the linear robber gets ${y}.`, A.arr('houses', a, { range: [1, a.length - 1] }), A.vars({ withoutLast: x, withoutFirst: y }));
  A.step(`The answer is the better of the two: ${Math.max(x, y)}.`, A.text('Result', Math.max(x, y), 'ok'));
}
A.scenario('Four houses', 'nums = [1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('Ends conflict', 'nums = [2,3,2]', () => run([2, 3, 2]));
""",
        ),
    ],
)
