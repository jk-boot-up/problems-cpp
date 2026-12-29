"""96. Unique Binary Search Trees"""

PROBLEM = dict(
    num=96,
    slug='unique-binary-search-trees',
    title='Unique Binary Search Trees',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return the number of structurally unique BSTs that store exactly the values `1..n`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 19`
""",
    test=r"""
static UniqueBSTs solution;

static void counts(int n, int expected) { expectEqual(expected, solution.numTrees(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 2);
    counts(3, 5);
    counts(4, 14);
    counts(19, 1767263190);
}
""",
    versions=[
        dict(
            name='Recursion over the root',
            idea='Choose each value as the root and multiply the numbers of both sides.',
            approach=r"""
**Direct translation.** With root `r`, there are `r - 1` smaller and `n - r` larger values. Every left tree can be combined with every right tree. The same sizes are computed again and again.

* Time: **O(3ⁿ)** — the calls triple with each further value.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class UniqueBSTs {
public:
    int numTrees(int n) {
        if (n <= 1) return 1;
        int count = 0;
        for (int root = 1; root <= n; ++root) count += numTrees(root - 1) * numTrees(n - root);
        return count;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  let c = 0; const f = m => { c++; if (m <= 1) return 1; let t = 0; for (let r = 1; r <= m; r++) t += f(r - 1) * f(m - r); return t; }, g = m => (m <= 1 ? 1 : [...Array(m).keys()].reduce((t, r) => t + g(r) * g(m - 1 - r), 0)); A.step(`The values 1 to ${n}.`, A.arr('values', [...Array(n).keys()].map(i => i + 1))); let t = 0; for (let r = 1; r <= n; r++) { const a = f(r - 1), b = f(n - r); t += a * b; A.step(`Root ${r}: ${r - 1} on the left and ${n - r} on the right, ${a} · ${b} = ${a * b}.`, A.arr('values', [...Array(n).keys()].map(i => i + 1), { hl: Object.fromEntries([...Array(n).keys()].map(i => [i, i < r - 1 ? 'sel' : i > r - 1 ? 'alt' : 'cur'])) }), A.vars({ total: t, calls: c + 1 })); } A.step(`${c + 1} calls for only ${n + 1} different sizes.`, A.arr('results by size', [...Array(n + 1).keys()].map(g))); A.step(`${t} trees.`, A.text('Result', t, 'ok'));
}
A.scenario('Four values', 'n = 4', () => run(4));
A.scenario('Three values', 'n = 3', () => run(3));
""",
        ),
        dict(
            name='Catalan DP',
            idea='Choosing root r splits 1..n into r−1 left values and n−r right values: G(n) = Σ G(r−1)·G(n−r) (Catalan numbers).',
            approach=r"""
**DP over sizes.** `G(0) = G(1) = 1`. For each size `k`, sum over every root `r`: the left subtree holds `r - 1` values and the right
`k - r`, and any left shape combines with any right shape.

* Time: **O(n²)** — n sizes × up to n roots.
* Space: **O(n)** — the G array.
""",
            code=r"""
class UniqueBSTs {
public:
    int numTrees(int n) {
        std::vector<int> g(n + 1);
        g[0] = 1;
        for (int k = 1; k <= n; ++k) {
            for (int root = 1; root <= k; ++root) g[k] += g[root - 1] * g[k - root];
        }
        return g[n];
    }
};
""",
            trace=r"""
function run(n) {
  const g = [1];
  A.step('G[k] is the number of BST shapes with k values. An empty tree counts as 1 shape.', A.arr('G', g));
  for (let k = 1; k <= n; k++) {
    let sum = 0; const parts = [];
    for (let r = 1; r <= k; r++) { sum += g[r - 1] * g[k - r]; parts.push(`${g[r - 1]}×${g[k - r]}`); }
    g.push(sum);
    A.step(`k = ${k}: each root r leaves r − 1 values on the left and ${k} − r on the right. Sum: ${parts.join(' + ')} = ${sum}.`, A.arr('G', g, { hl: { [k]: 'ok' } }));
  }
  A.step(`${g[n]} unique BSTs.`, A.text('Result', g[n], 'ok'));
}
A.scenario('n = 4', 'values 1..4', () => run(4));
""",
        ),
        dict(
            name='Catalan formula',
            idea='Compute the result directly from the previous Catalan number.',
            approach=r"""
**Closed form.** The numbers 1, 1, 2, 5, 14, … are the Catalan numbers with `C(k+1) = C(k) · 2(2k+1) / (k+2)`. The division always comes out even.

* Time: **O(n)** — one step per number.
* Space: **O(1)**
""",
            code=r"""
class UniqueBSTs {
public:
    int numTrees(int n) {
        long long catalan = 1;
        for (int k = 0; k < n; ++k) catalan = catalan * 2 * (2 * k + 1) / (k + 2);
        return static_cast<int>(catalan);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let c = 1; const L = [1]; A.step('No value: one empty tree.', A.arr('Catalan numbers', L)); for (let k = 0; k < n; k++) { const d = c * 2 * (2 * k + 1) / (k + 2); A.step(`${k + 1} value${k ? 's' : ''}: ${c} · ${2 * (2 * k + 1)} / ${k + 2} = ${d}.`, A.arr('Catalan numbers', [...L, d], { hl: { [k]: 'sel', [k + 1]: 'ok' } })); c = d; L.push(d); } A.step(`${c} trees.`, A.text('Result', c, 'ok'));
}
A.scenario('Four values', 'n = 4', () => run(4));
A.scenario('Eight values', 'n = 8', () => run(8));
""",
        ),
    ],
)
