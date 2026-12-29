"""1155. Number of Dice Rolls With Target Sum"""

PROBLEM = dict(
    num=1155,
    slug='number-of-dice-rolls-with-target-sum',
    title='Number of Dice Rolls With Target Sum',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Roll `n` dice with `k` faces each (`1..k`). Return the number of ordered outcomes whose faces sum to `target`, modulo `10^9 + 7`.

**Example**
```
n = 1, k = 6, target = 3   → 1
n = 2, k = 6, target = 7   → 6
n = 30, k = 30, target = 500 → 222616187
```

**Constraints**
* `1 <= n, k <= 30`, `1 <= target <= 1000`
""",
    test=r"""
static DiceRollsTargetSum solution;

static void ways(int n, int k, int target, int expected) {
    expectEqual(expected, solution.numRollsToTarget(n, k, target));
}

TEST(waysTable) {
    ways(1, 6, 3, 1);
    ways(2, 6, 7, 6);
    ways(30, 30, 500, 222616187);
    ways(2, 6, 13, 0);
    ways(3, 2, 4, 3);
}
""",
    versions=[
        dict(
            name='Recursion with memory',
            idea='Choose the first die and solve the rest with one die less.',
            approach=r"""
**Top-down.** The number of ways depends only on the number of dice and the missing sum. Without the memory, there would be `kⁿ` ways to follow. A value of `nullptr` means "not computed yet", because 0 is a possible result.

* Time: **O(n · target · k)** — `k` faces for each pair of dice and sum.
* Space: **O(n · target)** — the memory.
""",
            code=r"""
class DiceRollsTargetSum {
public:
    int numRollsToTarget(int n, int k, int target) {
        std::vector<std::vector<std::optional<int>>> memo(n + 1, std::vector<std::optional<int>>(target + 1));
        return count(n, k, target, memo);
    }

private:
    int count(int dice, int k, int rest, std::vector<std::vector<std::optional<int>>>& memo) {
        if (rest < 0) return 0;
        if (dice == 0) return rest == 0 ? 1 : 0;
        if (memo[dice][rest].has_value()) return *memo[dice][rest];
        int ways = 0;
        for (int face = 1; face <= k; ++face) ways = (ways + count(dice - 1, k, rest - face, memo)) % 1'000'000'007;
        memo[dice][rest] = ways;
        return ways;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(n, k, t) {
  const M = Array.from({ length: n + 1 }, () => Array(t + 1).fill('')); const V = (d, r) => A.grid('ways, row: dice, column: missing sum', M, { hl: { [`${d},${r}`]: 'cur' } }); A.step(`${n} dice with ${k} faces, sum ${t}.`, V(n, t)); let u = 0; const f = (d, r) => { if (r < 0) return 0; if (!d) return r ? 0 : 1; if (M[d][r] !== '') { u++; A.step(`${d} ${d > 1 ? 'dice' : 'die'}, sum ${r}: ${M[d][r]} is already stored.`, V(d, r), A.vars({ reused: u })); return M[d][r]; } let w = 0; for (let x = 1; x <= k; x++) w += f(d - 1, r - x); M[d][r] = w; A.step(`${d} ${d > 1 ? 'dice' : 'die'}, sum ${r}: ${w} way${w === 1 ? '' : 's'}.`, V(d, r), A.vars({ reused: u })); return w; }, r = f(n, t); A.step(`${r}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two dice', 'n = 2, k = 6, target 7', () => run(2, 6, 7));
A.scenario('Three small dice', 'n = 3, k = 3, target 6', () => run(3, 3, 6));
""",
        ),
        dict(
            name='DP over dice and sums',
            idea='ways[d][s] adds up ways[d − 1][s − f] over every face f of the last die.',
            approach=r"""
**Last die.** With one fewer die, every sum `s - f` for a face `f` extends to `s`. Keep one row `ways[s]` for the dice so far and build the
next row from it. Reduce modulo `10^9 + 7` as you add.

* Time: **O(n · target · k)** — `k` faces for each pair of dice and sum.
* Space: **O(target)** — two rows.
""",
            code=r"""
class DiceRollsTargetSum {
    static constexpr int MOD = 1'000'000'007;

public:
    int numRollsToTarget(int n, int k, int target) {
        std::vector<int> ways(target + 1);
        ways[0] = 1;
        for (int d = 1; d <= n; ++d) {
            std::vector<int> next(target + 1);
            for (int s = 1; s <= target; ++s)
                for (int f = 1; f <= k && f <= s; ++f) next[s] = (next[s] + ways[s - f]) % MOD;
            ways = std::move(next);
        }
        return ways[target];
    }
};
""",
            trace=r"""
function run(n, k, target) {
  let ways = new Array(target + 1).fill(0); ways[0] = 1; const rows = [ways.slice()];
  A.step(`With 0 dice, only sum 0 is possible (1 way). Each die adds a face from 1 to ${k}.`, A.grid('ways[dice][sum]', rows));
  for (let d = 1; d <= n; d++) {
    const next = new Array(target + 1).fill(0);
    for (let s = 1; s <= target; s++) for (let f = 1; f <= k && f <= s; f++) next[s] += ways[s - f];
    ways = next; rows.push(ways.slice());
    A.step(`${d} ${d === 1 ? 'die' : 'dice'}: ways[s] adds up the previous row at s − 1 … s − ${k}.`, A.grid('ways[dice][sum]', rows, { hl: Object.fromEntries(ways.map((v, s) => [`${d},${s}`, v ? 'cur' : ''])) }));
  }
  A.step(`${ways[target]} way${ways[target] === 1 ? '' : 's'} to roll ${target} with ${n} dice.`, A.grid('ways[dice][sum]', rows, { hl: { [`${n},${target}`]: 'ok' } }), A.text('Result', ways[target], 'ok'));
}
A.scenario('Two dice', 'n = 2, k = 6, target 7', () => run(2, 6, 7));
""",
        ),
    ],
)
