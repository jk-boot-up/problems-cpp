"""518. Coin Change II"""

PROBLEM = dict(
    num=518,
    slug='coin-change-ii',
    title='Coin Change II',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return the number of **combinations** of coins (unlimited supply) that make up `amount`. Order does not matter.

**Example**
```
amount = 5, coins = [1,2,5] → 4,   amount = 3, coins = [2] → 0,   amount = 10, coins = [10] → 1
```

**Constraints**
* `0 <= amount <= 5000`; `1 <= coins.length <= 300`
""",
    test=r"""
static CoinChangeII solution;

TEST(examples) {
    expectEqual(4, solution.change(5, {1, 2, 5}));
    expectEqual(0, solution.change(3, {2}));
    expectEqual(1, solution.change(10, {10}));
    expectEqual(1, solution.change(0, {7}));
}
""",
    versions=[
        dict(
            name='Recursion over the coins',
            idea='Use the current coin once more, or go to the next one.',
            approach=r"""
**Two choices.** By never returning to an earlier coin, each combination is counted in only one order. The same pair of coin and rest is solved many times.

* Time: **O(2^(c + a))** — `c` coins and amount `a`, with two calls per step.
* Space: **O(c + a)** — recursion depth.
""",
            code=r"""
class CoinChangeII {
public:
    int change(int amount, const std::vector<int>& coins) { return count(coins, 0, amount); }

private:
    int count(const std::vector<int>& coins, int i, int left) {
        if (left == 0) return 1;
        if (left < 0 || i == std::ssize(coins)) return 0;
        return count(coins, i, left - coins[i]) + count(coins, i + 1, left);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(t, C) {
  let n = 0; const P = [], O = []; const V = (i, l) => [A.arr('coins', C, { hl: { [i]: 'cur' } }), A.arr('used', P, { noIdx: true }), A.vars({ left: l, found: n })]; A.step(`Pay ${t}.`, V(-1, t)); const f = (i, l) => { if (!l) { n++; O.push(P.join('+') || 'nothing'); A.step(`${P.join(' + ') || 'Nothing'} is exact.`, V(-1, l), A.arr('combinations', O, { noIdx: true })); return; } if (l < 0) { A.step(`${P.join(' + ')} is too much.`, V(i, l)); return; } if (i === C.length) return; P.push(C[i]); f(i, l - C[i]); P.pop(); f(i + 1, l); }; f(0, t); A.step(`${n} combination${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Amount 5', 'coins 1, 2, 5', () => run(5, [1, 2, 5]));
A.scenario('Not payable', 'amount 3, coin 2', () => run(3, [2]));
""",
        ),
        dict(
            name='Unbounded knapsack counting',
            idea='Loop coins on the outside so each combination is counted once, in a fixed coin order.',
            approach=r"""
**Coins outer, amounts inner.** `ways[0] = 1`. For each coin `c`, for `a` from `c` up to `amount`: `ways[a] += ways[a - c]`. Because
coins are processed one at a time, `1+2` and `2+1` are not both counted.

* Time: **O(coins · amount)** — every pair.
* Space: **O(amount)** — one array.
""",
            code=r"""
class CoinChangeII {
public:
    int change(int amount, const std::vector<int>& coins) {
        std::vector<unsigned> ways(amount + 1);
        ways[0] = 1;
        for (int c : coins) {
            for (int a = c; a <= amount; ++a) ways[a] += ways[a - c];
        }
        return static_cast<int>(ways[amount]);
    }
};
""",
            trace=r"""
function run(amount, coins) {
  const ways = [1, ...new Array(amount).fill(0)];
  A.step('ways[a] counts coin combinations making a. Process one coin type at a time so order does not matter.', A.arr('ways', ways));
  coins.forEach(c => { for (let a = c; a <= amount; a++) ways[a] += ways[a - c]; A.step(`Allow coin ${c}: ways[a] += ways[a − ${c}].`, A.arr('ways', ways, { hl: Object.fromEntries([...Array(amount - c + 1)].map((_, t) => [c + t, 'sel'])) })); });
  A.step(`${ways[amount]} combinations make ${amount}.`, A.arr('ways', ways, { hl: { [amount]: 'ok' } }), A.text('Result', ways[amount], 'ok'));
}
A.scenario('amount = 5', 'coins = [1,2,5]', () => run(5, [1, 2, 5]));
""",
        ),
    ],
)
