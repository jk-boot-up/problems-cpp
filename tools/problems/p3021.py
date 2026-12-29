"""3021. Alice and Bob Playing Flower Game"""

PROBLEM = dict(
    num=3021,
    slug='alice-and-bob-playing-flower-game',
    title='Alice and Bob Playing Flower Game',
    diff='Medium',
    topic='Math',
    spec=r"""
Between two players on a circle there are `x` flowers on one side and `y` on the other. Alice begins; in turns, each takes one flower from either side. Whoever takes the last flower wins. Count the pairs `(x, y)` with `1 <= x <= n`, `1 <= y <= m` for which Alice wins.

**Example**
```
n = 3, m = 2 → 3   ((1,2), (2,1), (3,2))
n = 1, m = 1 → 0
```

**Constraints**
* `1 <= n, m <= 10^5`
""",
    test=r"""
static FlowerGame solution;

TEST(examples) {
    expectEqual(3LL, solution.flowerGame(3, 2));
    expectEqual(0LL, solution.flowerGame(1, 1));
    expectEqual(7LL, solution.flowerGame(3, 5));
    expectEqual(50000000LL, solution.flowerGame(10000, 10000));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Go through all pairs and count the odd sums.',
            approach=r"""
**Brute force.** This confirms the formula for small numbers; for `10^5` each, ten billion pairs are too many.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class FlowerGame {
public:
    long long flowerGame(int n, int m) {
        long long wins = 0;
        for (int x = 1; x <= n; ++x)
            for (int y = 1; y <= m; ++y)
                if ((x + y) % 2 == 1) ++wins;
        return wins;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(n, m) {
  let w = 0; const G = [...Array(n)].map(() => new Array(m).fill('')), H = {}; A.step('Test every pair.', A.grid('winner', G)); for (let x = 1; x <= n; x++) for (let y = 1; y <= m; y++) { const o = (x + y) % 2 === 1; if (o) w++; G[x - 1][y - 1] = o ? 'A' : 'B'; H[`${x - 1},${y - 1}`] = o ? 'ok' : 'bad'; A.step(`${x} + ${y} = ${x + y} flowers: ${o ? 'Alice' : 'Bob'} takes the last one.`, A.grid('winner', G, { hl: H }), A.vars({ wins: w })); } A.step(`${w} pairs.`, A.text('Result', w, 'ok'));
}
A.scenario('One size even', 'n = 3, m = 4', () => run(3, 4));
""",
        ),
        dict(
            name='Odd total',
            idea='Alice takes the last flower exactly if the total number of flowers is odd.',
            approach=r"""
**No decisions matter.** The game lasts exactly `x + y` moves, and Alice makes the odd ones. So `x + y` must be odd: one number even, the other odd. Counting both cases gives half of all pairs, rounded down.

* Time: **O(1)** — one multiplication.
* Space: **O(1)**
""",
            code=r"""
class FlowerGame {
public:
    long long flowerGame(int n, int m) { return static_cast<long long>(n) * m / 2; }
};
""",
            trace=r"""
function run(n, m) {
  const G = [...Array(n)].map((_, i) => [...Array(m)].map((_, j) => i + j + 2)), H = f => Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (f(i + 1, j + 1) ? [[`${i},${j}`, 'ok']] : [])))); A.step('Total number of flowers for each pair. Rows: x, columns: y.', A.grid('x + y', G)); A.step('Alice makes the moves 1, 3, 5, …: she needs an odd total.', A.grid('x + y', G, { hl: H((x, y) => (x + y) % 2) })); const o = Math.ceil(n / 2), e = n >> 1, p = Math.ceil(m / 2), q = m >> 1; A.step(`x odd, y even: ${o} · ${q} = ${o * q}.`, A.grid('x + y', G, { hl: H((x, y) => x % 2 && y % 2 === 0) })); A.step(`x even, y odd: ${e} · ${p} = ${e * p}.`, A.grid('x + y', G, { hl: H((x, y) => x % 2 === 0 && y % 2) })); const r = Math.floor(n * m / 2); A.step(`Together ⌊${n} · ${m} / 2⌋ = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Both sizes odd', 'n = 3, m = 5', () => run(3, 5));
A.scenario('One size even', 'n = 3, m = 2', () => run(3, 2));
""",
        ),
    ],
)
