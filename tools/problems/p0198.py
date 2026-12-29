"""198. House Robber"""

PROBLEM = dict(
    num=198,
    slug='house-robber',
    title='House Robber',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Houses along a street hold `nums[i]` money. You cannot rob two **adjacent** houses. Return the maximum amount you can rob.

**Example**
```
[1,2,3,1] → 4 (1 + 3),   [2,7,9,3,1] → 12 (2 + 9 + 1)
```

**Constraints**
* `1 <= nums.length <= 100`; `0 <= nums[i] <= 400`
""",
    test=r"""
static HouseRobber solution;

TEST(examples) {
    expectEqual(4, solution.rob({1, 2, 3, 1}));
    expectEqual(12, solution.rob({2, 7, 9, 3, 1}));
}

TEST(skipTwo) { expectEqual(4, solution.rob({2, 1, 1, 2})); }

TEST(single) { expectEqual(5, solution.rob({5})); }
""",
    versions=[
        dict(
            name='DP table',
            idea='Fill dp[i] = max(dp[i−1], dp[i−2] + nums[i]) in an array.',
            approach=r"""
**Full table.** Same recurrence, but every `dp[i]` is stored.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the dp array.
""",
            code=r"""
class HouseRobber {
public:
    int rob(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> dp(n + 1);  // dp[i] = best using the first i houses
        dp[1] = nums[0];
        for (int i = 2; i <= n; ++i) {
            dp[i] = std::max(dp[i - 1], dp[i - 2] + nums[i - 1]);
        }
        return dp[n];
    }
};
""",
            sc='n',
            trace=r"""
function run(a) {
  const dp = [0, a[0]];
  for (let i = 2; i <= a.length; i++) { dp.push(Math.max(dp[i - 1], dp[i - 2] + a[i - 1])); A.step(`dp[${i}] = max(${dp[i - 1]}, ${dp[i - 2]} + ${a[i - 1]}) = ${dp[i]}.`, A.arr('dp', dp, { hl: { [i]: 'ok' } })); }
  A.step(`Answer: ${dp[a.length]}. The table needs O(n) space.`, A.text('Result', dp[a.length], 'ok'));
}
A.scenario('Five houses', 'nums = [2,7,9,3,1]', () => run([2, 7, 9, 3, 1]));
""",
        ),
        dict(
            name='Two rolling variables',
            idea='At each house: either rob it (plus the best up to two houses back) or skip it (keep the best up to the previous house).',
            approach=r"""
**DP.** `best(i) = max(best(i-1), best(i-2) + nums[i])`. Keep only `prev2` and `prev1`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two variables.
""",
            code=r"""
class HouseRobber {
public:
    int rob(const std::vector<int>& nums) {
        int prev2 = 0, prev1 = 0;
        for (int x : nums) {
            int cur = std::max(prev1, prev2 + x);
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
};
""",
            trace=r"""
function run(a) {
  const best = [];
  A.step('best[i] is the most money from houses 0..i. At each house, either skip it or rob it plus best[i − 2].', A.arr('houses', a), A.arr('best', best));
  a.forEach((x, i) => {
    const skip = i ? best[i - 1] : 0, take = (i > 1 ? best[i - 2] : 0) + x;
    best.push(Math.max(skip, take));
    A.step(`House ${i} (${x}): skip it for ${skip}, or rob it for ${i > 1 ? best[i - 2] : 0} + ${x} = ${take}. Best: ${best[i]}.`, A.arr('houses', a, { hl: { [i]: take >= skip ? 'ok' : 'dim' } }), A.arr('best', best, { hl: { [i]: 'cur', ...(i ? { [i - 1]: 'sel' } : {}), ...(i > 1 ? { [i - 2]: 'alt' } : {}) } }));
  });
  A.step(`The maximum is ${best[best.length - 1]}.`, A.text('Result', best[best.length - 1], 'ok'));
}
A.scenario('Five houses', 'nums = [2,7,9,3,1]', () => run([2, 7, 9, 3, 1]));
A.scenario('Skip two in a row', 'nums = [2,1,1,2]', () => run([2, 1, 1, 2]));
""",
        ),
    ],
)
