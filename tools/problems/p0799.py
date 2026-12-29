"""799. Champagne Tower"""

PROBLEM = dict(
    num=799,
    slug='champagne-tower',
    title='Champagne Tower',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Glasses form a pyramid with `i + 1` glasses in row `i`. `poured` cups are poured into the top glass; what a full glass cannot hold flows in equal parts to the two glasses below. Return how full glass `query_glass` in row `query_row` is.

**Example**
```
poured = 1, row 1, glass 1 → 0.0
poured = 2, row 1, glass 1 → 0.5
poured = 100000009, row 33, glass 17 → 1.0
```

**Constraints**
* `0 <= poured <= 10^9`, `query_row < 100`
""",
    test=r"""
static ChampagneTower solution;

TEST(examples) {
    expectNear(0.0, solution.champagneTower(1, 1, 1), 1e-5);
    expectNear(0.5, solution.champagneTower(2, 1, 1), 1e-5);
    expectNear(1.0, solution.champagneTower(100000009, 33, 17), 1e-5);
    expectNear(0.25, solution.champagneTower(4, 2, 0), 1e-5);
}
""",
    versions=[
        dict(
            name='Ask the glasses above',
            idea='A glass receives half of the overflow of its two upper neighbours.',
            approach=r"""
**Top down with memory.** The amount of a glass is defined by the two above it. Without storing the results, the number of calls would double with each row.

* Time: **O(r²)** — each glass once.
* Space: **O(r²)** — the stored amounts.
""",
            code=r"""
class ChampagneTower {
    std::vector<std::vector<double>> memo;
    int poured = 0;

public:
    double champagneTower(int poured, int query_row, int query_glass) {
        this->poured = poured;
        memo.assign(query_row + 1, std::vector<double>(query_row + 1, -1));
        return std::min<double>(1, amount(query_row, query_glass));
    }

private:
    double amount(int row, int glass) {
        if (glass < 0 || glass > row) return 0;
        if (row == 0) return poured;
        if (memo[row][glass] < 0) {
            double left = std::max<double>(0, amount(row - 1, glass - 1) - 1),
                   right = std::max<double>(0, amount(row - 1, glass) - 1);
            memo[row][glass] = (left + right) / 2;
        }
        return memo[row][glass];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(p, R, G) {
  const M = [...Array(R + 1)].map((_, r) => [...Array(R + 1)].map((_, g) => (g <= r ? '?' : ''))); A.step(`How much arrives at row ${R}, glass ${G}?`, A.grid('amount', M, { hl: { [`${R},${G}`]: 'cur' } })); const f = (r, g) => { if (g < 0 || g > r) return 0; if (M[r][g] !== '?') return M[r][g]; if (!r) { M[0][0] = p; A.step(`The top glass gets ${p}.`, A.grid('amount', M, { hl: { '0,0': 'ok' } })); return p; } const a = Math.max(0, f(r - 1, g - 1) - 1), b = Math.max(0, f(r - 1, g) - 1); M[r][g] = +((a + b) / 2).toFixed(4); A.step(`Row ${r}, glass ${g}: (${+a.toFixed(3)} + ${+b.toFixed(3)}) / 2 = ${M[r][g]}.`, A.grid('amount', M, { hl: { [`${r},${g}`]: 'ok', [`${r - 1},${g - 1}`]: 'alt', [`${r - 1},${g}`]: 'alt' } })); return M[r][g]; }; const x = Math.min(1, f(R, G)); A.step(`The glass is filled to ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Six cups', 'row 3, glass 1', () => run(6, 3, 1));
""",
        ),
        dict(
            name='Pour row by row',
            idea='Let everything flow into a glass first and pass on half of what is above one cup to each side.',
            approach=r"""
**Simulate amounts, not time.** Compute how much arrives at each glass in total. The next row gets `(amount - 1) / 2` from every overflowing glass on both sides. Going from right to left allows a single array.

* Time: **O(r²)** — all glasses down to row `r`.
* Space: **O(r)** — one row.
""",
            code=r"""
class ChampagneTower {
public:
    double champagneTower(int poured, int query_row, int query_glass) {
        std::vector<double> row(query_row + 2);
        row[0] = poured;
        for (int r = 0; r < query_row; ++r) {
            for (int g = r; g >= 0; --g) {
                double half = std::max<double>(0, (row[g] - 1) / 2);
                row[g + 1] += half;
                row[g] = half;
            }
        }
        return std::min<double>(1, row[query_glass]);
    }
};
""",
            trace=r"""
function run(p, R, G) {
  const T = [...Array(R + 1)].map((_, r) => [...Array(R + 1)].map((_, g) => (g <= r ? 0 : ''))), S = () => A.grid('amount arriving at each glass', T.map(r => r.map(x => (x === '' ? '' : +x.toFixed(3))))); const H = h => A.grid('amount arriving at each glass', T.map(r => r.map(x => (x === '' ? '' : +x.toFixed(3)))), { hl: h }); T[0][0] = p; A.step(`Pour ${p} cups into the top glass.`, H({ '0,0': 'cur' })); for (let r = 0; r < R; r++) for (let g = 0; g <= r; g++) { const o = Math.max(0, T[r][g] - 1); if (o) { T[r + 1][g] += o / 2; T[r + 1][g + 1] += o / 2; } A.step(o ? `Row ${r}, glass ${g}: ${+o.toFixed(3)} flows over, half to each side.` : `Row ${r}, glass ${g}: nothing flows over.`, H({ [`${r},${g}`]: 'cur', ...(o ? { [`${r + 1},${g}`]: 'ok', [`${r + 1},${g + 1}`]: 'ok' } : {}) })); } const x = Math.min(1, T[R][G]); A.step(`Row ${R}, glass ${G}: ${x < T[R][G] ? 'full' : `${x}`}.`, H({ [`${R},${G}`]: 'ok' }), A.text('Result', +x.toFixed(5), 'ok'));
}
A.scenario('Six cups', 'row 3, glass 1', () => run(6, 3, 1));
A.scenario('Two cups', 'row 1, glass 1', () => run(2, 1, 1));
""",
        ),
    ],
)
