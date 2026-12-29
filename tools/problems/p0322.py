"""322. Coin Change"""

PROBLEM = dict(
    num=322,
    slug='coin-change',
    title='Coin Change',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Given coin denominations `coins` (unlimited supply of each) and an `amount`, return the fewest coins that add up to `amount`, or `-1`
if it is impossible.

**Example**
```
coins = [1,2,5], amount = 11 → 3 (5 + 5 + 1)
coins = [2],     amount = 3  → -1
coins = [1],     amount = 0  → 0
```

**Constraints**
* `1 <= coins.length <= 12`; `1 <= coins[i] <= 2^31 - 1`; `0 <= amount <= 10^4`
""",
    test=r"""
static CoinChange solution;

TEST(examples) {
    expectEqual(3, solution.coinChange({1, 2, 5}, 11));
    expectEqual(-1, solution.coinChange({2}, 3));
    expectEqual(0, solution.coinChange({1}, 0));
}

TEST(greedyFails) { expectEqual(2, solution.coinChange({1, 3, 4}, 6)); }

TEST(hugeCoin) { expectEqual(1, solution.coinChange({2147483647, 1}, 1)); }
""",
    versions=[
        dict(
            name='Top-down memoized recursion',
            idea='minCoins(a) = 1 + min over coins of minCoins(a − coin), with answers cached in an array.',
            approach=r"""
**Memoized recursion.** `solve(a)`: 0 for `a == 0`, -1 for `a < 0`, otherwise try every coin; cache results in `memo[a]`.

* Time: **O(amount · coins)** — each amount is solved once, trying every coin.
* Space: **O(amount)** — the memo array and the recursion depth.
""",
            code=r"""
class CoinChange {
    std::vector<int> memo;

public:
    int coinChange(const std::vector<int>& coins, int amount) {
        memo.assign(amount + 1, INT_MIN);
        return solve(coins, amount);
    }

private:
    int solve(const std::vector<int>& coins, int a) {
        if (a == 0) return 0;
        if (memo[a] != INT_MIN) return memo[a];
        int best = INT_MAX;
        for (int c : coins) {
            if (c <= a) {
                int sub = solve(coins, a - c);
                if (sub >= 0) best = std::min(best, sub + 1);
            }
        }
        return memo[a] = best == INT_MAX ? -1 : best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(coins, amount) {
  const memo = new Array(amount + 1).fill('');
  memo[0] = 0;
  const solve = a => { if (memo[a] !== '') return memo[a]; let best = Infinity; for (const c of coins) if (c <= a) { const s = solve(a - c); if (s >= 0) best = Math.min(best, s + 1); } memo[a] = best === Infinity ? -1 : best; A.step(`solve(${a}) = ${memo[a]}.`, A.arr('memo', memo, { hl: { [a]: 'ok' } })); return memo[a]; };
  A.step(`Answer: ${solve(amount)}.`, A.text('Result', memo[amount], 'ok'));
}
A.scenario('Greedy would fail', 'coins = [1,3,4], amount = 6', () => run([1, 3, 4], 6));
""",
        ),
        dict(
            name='Bottom-up DP',
            idea='dp[a] = 1 + the minimum of dp[a − coin] over all coins; build it up from amount 0.',
            approach=r"""
**Unbounded knapsack.** `dp[0] = 0`, every other entry starts at "infinity" (`amount + 1`). For `a = 1..amount` and each coin `c <= a`,
`dp[a] = min(dp[a], dp[a - c] + 1)`.

* Time: **O(amount · coins)** — every amount tries every coin.
* Space: **O(amount)** — the dp array.
""",
            code=r"""
class CoinChange {
public:
    int coinChange(const std::vector<int>& coins, int amount) {
        std::vector<int> dp(amount + 1, amount + 1);
        dp[0] = 0;
        for (int a = 1; a <= amount; ++a) {
            for (int c : coins) {
                if (c <= a) dp[a] = std::min(dp[a], dp[a - c] + 1);
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
};
""",
            trace=r"""
function run(coins, amount) {
  const dp = [0, ...new Array(amount).fill('∞')];
  A.step(`dp[a] is the fewest coins making amount a. dp[0] = 0. Coins: ${coins.join(', ')}.`, A.arr('dp', dp));
  for (let a = 1; a <= amount; a++) {
    let best = Infinity, via = null;
    for (const c of coins) if (c <= a && dp[a - c] !== '∞' && dp[a - c] + 1 < best) { best = dp[a - c] + 1; via = c; }
    dp[a] = best === Infinity ? '∞' : best;
    A.step(via ? `dp[${a}]: the best last coin is ${via}, so 1 + dp[${a - via}] = ${best}.` : `dp[${a}]: no coin combination makes ${a}.`, A.arr('dp', dp, { hl: { [a]: via ? 'ok' : 'bad', ...(via ? { [a - via]: 'sel' } : {}) } }));
  }
  const r = dp[amount] === '∞' ? -1 : dp[amount];
  A.step(r < 0 ? `${amount} cannot be made.` : `${amount} needs ${r} coins.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Greedy would fail', 'coins = [1,3,4], amount = 6', () => run([1, 3, 4], 6));
A.scenario('Impossible', 'coins = [2], amount = 3', () => run([2], 3));
""",
        ),
    ],
)
