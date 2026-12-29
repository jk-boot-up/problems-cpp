"""765. Couples Holding Hands"""

PROBLEM = dict(
    num=765,
    slug='couples-holding-hands',
    title='Couples Holding Hands',
    diff='Hard',
    topic='Greedy',
    spec=r"""
`2n` people sit in a row of sofas for two. Person `2k` and person `2k + 1` are a couple. Return the fewest swaps of two people so that each couple shares a sofa.

**Example**
```
[0,2,1,3] → 1
[3,2,0,1] → 0
```

**Constraints**
* `2 <= n <= 30`
""",
    test=r"""
static CouplesHoldingHands solution;

TEST(examples) {
    expectEqual(1, solution.minSwapsCouples({0, 2, 1, 3}));
    expectEqual(0, solution.minSwapsCouples({3, 2, 0, 1}));
    expectEqual(2, solution.minSwapsCouples({0, 2, 4, 1, 3, 5}));
}
""",
    versions=[
        dict(
            name='Union find over couples',
            idea='People on one sofa connect their couples; each group of k couples needs k − 1 swaps.',
            approach=r"""
**Count connections.** Couples are nodes and each sofa joins the couples of its two people. A union that joins two different groups stands for one swap.

* Time: **O(n log n)** — `n` unions with path halving.
* Space: **O(n)** — the parent array.
""",
            code=r"""
class CouplesHoldingHands {
public:
    int minSwapsCouples(const std::vector<int>& row) {
        std::vector<int> parent(std::ssize(row) / 2);
        for (int i = 0; i < std::ssize(parent); ++i) parent[i] = i;
        int swaps = 0;
        for (int i = 0; i < std::ssize(row); i += 2) {
            int a = find(parent, row[i] / 2), b = find(parent, row[i + 1] / 2);
            if (a == b) continue;
            parent[a] = b;
            ++swaps;
        }
        return swaps;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(r) {
  const n = r.length / 2, p = [...Array(n).keys()], f = x => (p[x] === x ? x : f(p[x])), E = []; let s = 0; const N = [...Array(n).keys()].map(i => ({ id: i, label: `${2 * i},${2 * i + 1}`, x: Math.round(180 + 110 * Math.sin(2 * Math.PI * i / n)), y: Math.round(140 - 95 * Math.cos(2 * Math.PI * i / n)) })); A.step('Each couple is a node; each sofa connects two couples.', A.arr('row', r), A.graph('couples', N, E)); for (let i = 0; i < r.length; i += 2) { const x = r[i] >> 1, y = r[i + 1] >> 1, a = f(x), b = f(y); if (x !== y) E.push([x, y]); if (a !== b) { p[a] = b; s++; } A.step(x === y ? `${r[i]} and ${r[i + 1]} are a couple.` : a === b ? `Sofa with ${r[i]} and ${r[i + 1]}: these couples are already connected.` : `Sofa with ${r[i]} and ${r[i + 1]} joins two groups: one swap.`, A.arr('row', r, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.graph('couples', N, E, { hl: { [x]: 'ok', [y]: 'ok' } }), A.vars({ swaps: s })); } A.step(`${s} swaps.`, A.text('Result', s, 'ok'));
}
A.scenario('Three mixed couples', '[0,2,4,1,3,5]', () => run([0, 2, 4, 1, 3, 5]));
""",
        ),
        dict(
            name='Swap the partner next to you',
            idea='Go sofa by sofa and bring in the missing partner with one swap.',
            approach=r"""
**Fix one sofa per swap.** Keep the first person of a sofa and swap the partner into the second seat. Couples that are mixed up over `k` sofas need exactly `k - 1` swaps, because each swap can separate at most one sofa from such a group. The greedy way does just that. `x ^ 1` is the partner of `x`; a position array finds them at once.

* Time: **O(n)** — one step per sofa.
* Space: **O(n)** — positions of the people.
""",
            code=r"""
class CouplesHoldingHands {
public:
    int minSwapsCouples(std::vector<int> row) {
        std::vector<int> seat(row.size());
        for (int i = 0; i < std::ssize(row); ++i) seat[row[i]] = i;
        int swaps = 0;
        for (int i = 0; i < std::ssize(row); i += 2) {
            int partner = row[i] ^ 1, other = row[i + 1];
            if (other == partner) continue;
            int from = seat[partner];
            row[from] = other;
            seat[other] = from;
            row[i + 1] = partner;
            seat[partner] = i + 1;
            ++swaps;
        }
        return swaps;
    }
};
""",
            trace=r"""
function run(r) {
  r = r.slice(); let n = 0; const S = () => A.arr('sofas', r.reduce((o, x, i) => (i % 2 ? o : [...o, `${x} ${r[i + 1]}`]), []), { noIdx: true }); A.step('Couples are 0 and 1, 2 and 3, and so on.', A.arr('row', r), S()); for (let i = 0; i < r.length; i += 2) { const p = r[i] ^ 1; if (r[i + 1] === p) { A.step(`${r[i]} and ${p} already sit together.`, A.arr('row', r, { hl: { [i]: 'ok', [i + 1]: 'ok' } }), A.vars({ swaps: n })); continue; } const k = r.indexOf(p); A.step(`${r[i]} needs ${p}, who sits at ${k}. Swap with ${r[i + 1]}.`, A.arr('row', r, { hl: { [i]: 'cur', [i + 1]: 'bad', [k]: 'ok' } }), A.vars({ swaps: ++n })); [r[i + 1], r[k]] = [r[k], r[i + 1]]; A.step('This sofa is done.', A.arr('row', r, { hl: { [i]: 'ok', [i + 1]: 'ok' } }), S()); } A.step(`${n} swaps.`, A.text('Result', n, 'ok'));
}
A.scenario('Three mixed couples', '[0,2,4,1,3,5]', () => run([0, 2, 4, 1, 3, 5]));
A.scenario('One sofa is right', '[0,1,2,4,3,5]', () => run([0, 1, 2, 4, 3, 5]));
""",
        ),
    ],
)
