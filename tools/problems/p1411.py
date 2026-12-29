"""1411. Number of Ways to Paint N × 3 Grid"""

PROBLEM = dict(
    num=1411,
    slug='number-of-ways-to-paint-n-3-grid',
    title='Number of Ways to Paint N × 3 Grid',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Paint an `n × 3` grid with three colors so that neighbouring cells differ, horizontally and vertically. Return the number of ways modulo `10^9 + 7`.

**Example**
```
n = 1    → 12
n = 5000 → 30228214
```

**Constraints**
* `1 <= n <= 5000`
""",
    test=r"""
static PaintGrid solution;

TEST(examples) {
    expectEqual(12, solution.numOfWays(1));
    expectEqual(54, solution.numOfWays(2));
    expectEqual(246, solution.numOfWays(3));
    expectEqual(30228214, solution.numOfWays(5000));
}
""",
    versions=[
        dict(
            name='Row by row',
            idea='Keep the number of ways that end in each kind of row.',
            approach=r"""
**Two numbers.** `aba = 3 · aba + 2 · abc` and `abc = 2 · aba + 2 · abc`. For example, below RGR fit GRG, GYG, YRY (kind ABA) and GRY, YRG (kind ABC).

* Time: **O(n)** — one step per row.
* Space: **O(1)**
""",
            code=r"""
class PaintGrid {
public:
    int numOfWays(int n) {
        long long aba = 6, abc = 6;
        for (int row = 1; row < n; ++row) {
            long long next = (3 * aba + 2 * abc) % 1'000'000'007;
            abc = 2 * (aba + abc) % 1'000'000'007;
            aba = next;
        }
        return static_cast<int>((aba + abc) % 1'000'000'007);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let a = 6, b = 6; const r = (p, l) => { const o = []; for (const x of 'RGY') for (const y of 'RGY') for (const z of 'RGY') if (x !== y && y !== z && x !== p[0] && y !== p[1] && z !== p[2]) o.push(x + y + z); return o; }; for (const p of ['RGR', 'RGY']) { const o = r(p); A.step(`Below ${p} fit ${o.length} rows: ${o.filter(q => q[0] === q[2]).length} of kind ABA, ${o.filter(q => q[0] !== q[2]).length} of kind ABC.`, A.chars('row', p), A.arr('rows below', o, { noIdx: true, hl: Object.fromEntries(o.map((q, i) => [i, q[0] === q[2] ? 'ok' : 'alt'])) })); } A.step('First row: 6 of each kind.', A.vars({ row: 1, ABA: a, ABC: b })); for (let i = 2; i <= n; i++) { const c = 3 * a + 2 * b, d = 2 * a + 2 * b; A.step(`Row ${i}: 3 · ${a} + 2 · ${b} = ${c} and 2 · ${a} + 2 · ${b} = ${d}.`, A.vars({ row: i, ABA: c, ABC: d })); a = c; b = d; } A.step(`${a} + ${b} = ${a + b} ways.`, A.text('Result', a + b, 'ok'));
}
A.scenario('Four rows', 'n = 4', () => run(4));
""",
        ),
        dict(
            name='Matrix power',
            idea='Rows have only two kinds of patterns, and the step to the next row is always the same matrix.',
            approach=r"""
**Two kinds of rows.** ABA uses two colors, ABC all three; there are 6 rows of each kind. Below an ABA row fit 3 of kind ABA and 2 of kind ABC; below an ABC row fit 2 and 2. With the matrix `[[3,2],[2,2]]`, the counts after `n` rows are its power `n - 1` times `(6, 6)`. Repeated squaring computes the power in few steps.

* Time: **O(log n)** — one squaring per bit of `n`.
* Space: **O(1)** — 2 × 2 matrices.
""",
            code=r"""
class PaintGrid {
    static constexpr int MOD = 1'000'000'007;

public:
    int numOfWays(int n) {
        std::vector<std::vector<long long>> power = {{3, 2}, {2, 2}};
        std::vector<std::vector<long long>> result = {{1, 0}, {0, 1}};
        for (int e = n - 1; e > 0; e >>= 1) {
            if ((e & 1) == 1) result = multiply(result, power);
            power = multiply(power, power);
        }
        return static_cast<int>(6 * (result[0][0] + result[0][1] + result[1][0] + result[1][1]) % MOD);
    }

private:
    std::vector<std::vector<long long>> multiply(const std::vector<std::vector<long long>>& a,
                                                 const std::vector<std::vector<long long>>& b) {
        std::vector<std::vector<long long>> c(2, std::vector<long long>(2));
        for (int i = 0; i < 2; ++i)
            for (int j = 0; j < 2; ++j) c[i][j] = (a[i][0] * b[0][j] + a[i][1] * b[1][j]) % MOD;
        return c;
    }
};
""",
            trace=r"""
function run(n) {
  const X = (a, b) => [0, 1].map(i => [0, 1].map(j => a[i][0] * b[0][j] + a[i][1] * b[1][j])); let P = [[3, 2], [2, 2]], R = [[1, 0], [0, 1]], e = n - 1, k = 1; A.step(`Going to the next row multiplies by this matrix. It is needed ${e} times.`, A.grid('one row further', P), A.vars({ exponent: e, binary: e.toString(2) })); while (e) { if (e & 1) { R = X(R, P); A.step(`Bit is 1: multiply the result by the power ${k}.`, A.grid(`power ${k}`, P), A.grid('result', R, { hl: { '0,0': 'ok', '0,1': 'ok', '1,0': 'ok', '1,1': 'ok' } }), A.vars({ 'bits left': e.toString(2) })); } else A.step('Bit is 0: the result stays.', A.grid(`power ${k}`, P), A.grid('result', R), A.vars({ 'bits left': e.toString(2) })); e >>= 1; if (e) { P = X(P, P); k *= 2; A.step(`Square: this is ${k} rows at once.`, A.grid(`power ${k}`, P), A.grid('result', R)); } } const s = R.flat().reduce((a, b) => a + b); A.step(`6 × (${R.flat().join(' + ')}) = ${6 * s} ways for ${n} rows.`, A.text('Result', 6 * s, 'ok'));
}
A.scenario('Six rows', 'n = 6', () => run(6));
A.scenario('Four rows', 'n = 4', () => run(4));
""",
        ),
    ],
)
