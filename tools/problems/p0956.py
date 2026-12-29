"""956. Tallest Billboard"""

PROBLEM = dict(
    num=956,
    slug='tallest-billboard',
    title='Tallest Billboard',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Weld rods together to two supports of equal height; not all rods must be used. Return the largest possible height, or 0.

**Example**
```
[1,2,3,6]     → 6
[1,2,3,4,5,6] → 10
[1,2]         → 0
```

**Constraints**
* up to `20` rods with a total length of at most `5000`
""",
    test=r"""
static TallestBillboard solution;

TEST(examples) {
    expectEqual(6, solution.tallestBillboard({1, 2, 3, 6}));
    expectEqual(10, solution.tallestBillboard({1, 2, 3, 4, 5, 6}));
    expectEqual(0, solution.tallestBillboard({1, 2}));
}
""",
    versions=[
        dict(
            name='Three choices per rod',
            idea='Put each rod on the left, on the right, or leave it out.',
            approach=r"""
**Brute force.** Ways that cannot beat the best height any more are cut off: the rods left must be able to bring both supports above it.

* Time: **O(3^n)** — three choices per rod.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class TallestBillboard {
    int best = 0;

public:
    int tallestBillboard(const std::vector<int>& rods) {
        int total = 0;
        for (int r : rods) total += r;
        best = 0;
        place(rods, 0, 0, 0, total);
        return best;
    }

private:
    void place(const std::vector<int>& rods, int i, int left, int right, int rest) {
        if (left == right) best = std::max(best, left);
        if (i == std::ssize(rods) || left + right + rest <= 2 * best) return;
        rest -= rods[i];
        place(rods, i + 1, left + rods[i], right, rest);
        place(rods, i + 1, left, right + rods[i], rest);
        place(rods, i + 1, left, right, rest);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(R) {
  let b = 0; const C = []; A.step('Each rod: left, right or unused.', A.arr('rods', R)); const f = (i, l, r, q) => { const n = l === r && l > b; if (n) b = l; if (i === R.length || l + r + q <= 2 * b) { A.step(`${C.join(', ') || 'Nothing'}: ${l} and ${r}${n ? ', a new best height' : i < R.length ? ', cannot get better' : ''}.`, A.arr('rods', R, { hl: Object.fromEntries(C.map((c, j) => [j, c === 'left' ? 'ok' : c === 'right' ? 'alt' : ''])) }), A.vars({ left: l, right: r, best: b })); return; } for (const [c, x, y] of [['left', R[i], 0], ['right', 0, R[i]], ['unused', 0, 0]]) { C.push(c); f(i + 1, l + x, r + y, q - R[i]); C.pop(); } }; f(0, 0, 0, R.reduce((x, y) => x + y)); A.step(`Height ${b}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Two against one', '[3,1,2]', () => run([3, 1, 2]));
""",
        ),
        dict(
            name='Best height for each difference',
            idea='Only the difference of both supports matters; for each one, keep the tallest lower support.',
            approach=r"""
**DP over differences.** `low[d]` is the largest height of the lower support if the other one is higher by `d`. A new rod can be left out, put on the higher support (`d + rod`), or on the lower one: then the difference is `|d - rod|`, and the lower height grows by `min(d, rod)`. At the end, `low[0]` is the answer.

* Time: **O(n · S)** — `S` is the total length of all rods.
* Space: **O(S)** — two arrays.
""",
            code=r"""
class TallestBillboard {
public:
    int tallestBillboard(const std::vector<int>& rods) {
        int total = 0;
        for (int r : rods) total += r;
        std::vector<int> low(total + 1, -1);
        low[0] = 0;
        for (int rod : rods) {
            std::vector<int> before = low;
            for (int d = 0; d + rod <= total; ++d) {
                if (before[d] < 0) continue;
                low[d + rod] = std::max(low[d + rod], before[d]);
                int e = std::abs(d - rod);
                low[e] = std::max(low[e], before[d] + std::min(d, rod));
            }
        }
        return low[0];
    }
};
""",
            trace=r"""
function run(R) {
  let L = { 0: 0 }; A.step('Without rods: difference 0, lower height 0.', A.arr('rods', R), A.map('difference: lower height', L)); R.forEach((r, i) => { const B = { ...L }, C = new Set(); for (const [k, v] of Object.entries(B)) { const d = +k; for (const [e, h] of [[d + r, v], [Math.abs(d - r), v + Math.min(d, r)]]) if (!(e in L) || L[e] < h) { L[e] = h; C.add(e); } } A.step(`Rod ${r}: new or better for the differences ${[...C].sort((a, b) => a - b).join(', ') || 'none'}.`, A.arr('rods', R, { hl: { [i]: 'cur' } }), A.map('difference: lower height', L, { hl: 0 })); }); A.step(`Difference 0 allows height ${L[0]}.`, A.map('difference: lower height', L, { hl: 0 })); A.step(L[0] ? `Height ${L[0]}.` : 'No billboard is possible.', A.text('Result', L[0], L[0] ? 'ok' : 'bad'));
}
A.scenario('One rod against three', '[1,2,3,6]', () => run([1, 2, 3, 6]));
A.scenario('Not possible', '[1,2,4]', () => run([1, 2, 4]));
""",
        ),
    ],
)
