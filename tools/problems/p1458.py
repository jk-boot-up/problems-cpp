"""1458. Max Dot Product of Two Subsequences"""

PROBLEM = dict(
    num=1458,
    slug='max-dot-product-of-two-subsequences',
    title='Max Dot Product of Two Subsequences',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Choose non-empty subsequences of equal length from `nums1` and `nums2`. Return the largest possible dot product.

**Example**
```
[2,1,-2,5], [3,0,-6] → 18   (2·3 + (-2)·(-6))
[3,-2], [2,-6,7]     → 21
[-1,-1], [1,1]       → -1
```

**Constraints**
* up to `500` numbers each, from `-1000` to `1000`
""",
    test=r"""
static MaxDotProduct solution;

TEST(examples) {
    expectEqual(18, solution.maxDotProduct({2, 1, -2, 5}, {3, 0, -6}));
    expectEqual(21, solution.maxDotProduct({3, -2}, {2, -6, 7}));
    expectEqual(-1, solution.maxDotProduct({-1, -1}, {1, 1}));
}
""",
    versions=[
        dict(
            name='Choose every next pair',
            idea='Take any later pair as the next one and try all of them.',
            approach=r"""
**Recursion.** From positions `i` and `j`, each pair further to the right can come next; stopping is allowed after the first pair.

* Time: **O(2^(n+m))** — all pairs of subsequences of equal length.
* Space: **O(n)** — recursion depth, for the shorter array.
""",
            code=r"""
class MaxDotProduct {
public:
    int maxDotProduct(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int best = INT_MIN;
        for (int i = 0; i < std::ssize(nums1); ++i)
            for (int j = 0; j < std::ssize(nums2); ++j)
                best = std::max(best, nums1[i] * nums2[j] + std::max(0, rest(nums1, nums2, i + 1, j + 1)));
        return best;
    }

private:
    int rest(const std::vector<int>& a, const std::vector<int>& b, int from1, int from2) {
        int best = 0;  // stop here
        for (int i = from1; i < std::ssize(a); ++i)
            for (int j = from2; j < std::ssize(b); ++j) best = std::max(best, a[i] * b[j] + rest(a, b, i + 1, j + 1));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, b) {
  let m = -Infinity; const P = []; A.step('Choose pairs from left to right.', A.arr('nums1', a), A.arr('nums2', b)); const f = (i, j, s) => { for (let x = i; x < a.length; x++) for (let y = j; y < b.length; y++) { P.push([x, y]); const t = s + a[x] * b[y], n = t > m; m = Math.max(m, t); A.step(`${P.map(([p, q]) => `${a[p]} · ${b[q]}`).join(' + ')} = ${t}${n ? ', the best so far' : ''}.`, A.arr('nums1', a, { hl: Object.fromEntries(P.map(p => [p[0], n ? 'ok' : 'cur'])) }), A.arr('nums2', b, { hl: Object.fromEntries(P.map(p => [p[1], n ? 'ok' : 'cur'])) }), A.vars({ best: m })); f(x + 1, y + 1, t); P.pop(); } }; f(0, 0, 0); A.step(`Largest dot product ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('One pair is best', '2 and 3 numbers', () => run([3, -2], [2, -6, 7]));
""",
        ),
        dict(
            name='Pairs of prefixes',
            idea='Either the last two numbers are multiplied, or one of them is left out.',
            approach=r"""
**DP with "start here".** `best[i][j]` is the answer for the first `i` and `j` numbers. Pair the last two: their product, plus `best[i-1][j-1]` if that is positive. Or leave out one of them. Because a negative rest is not used, the subsequences are never empty and never made worse. One row is enough.

* Time: **O(n · m)** — constant work per pair of prefixes.
* Space: **O(m)** — one row.
""",
            code=r"""
class MaxDotProduct {
public:
    int maxDotProduct(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int m = std::ssize(nums2);
        std::vector<int> best(m + 1, INT_MIN);
        for (int a : nums1) {
            int diagonal = INT_MIN;
            for (int j = 1; j <= m; ++j) {
                int above = best[j];
                int paired = a * nums2[j - 1] + std::max(0, diagonal);
                best[j] = std::max(paired, std::max(above, best[j - 1]));
                diagonal = above;
            }
        }
        return best[m];
    }
};
""",
            trace=r"""
function run(a, b) {
  const D = a.map(() => b.map(() => '')), g = (i, j) => (i < 0 || j < 0 ? -Infinity : D[i][j]); A.step('Rows: numbers of the first array, columns: numbers of the second.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => b.forEach((y, j) => { const d = g(i - 1, j - 1), p = x * y + Math.max(0, d), r = Math.max(p, g(i - 1, j), g(i, j - 1)); D[i][j] = r; A.step(`${x} · ${y} = ${x * y + 0}${d > 0 ? `, plus ${d}` : ''}: ${r === p ? `use the pair, ${r}` : `better leave one out, ${r}`}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('nums2', b, { hl: { [j]: 'cur' } }), A.grid('best', D, { hl: { [`${i},${j}`]: r === p ? 'ok' : 'cur' } })); })); const r = D.at(-1).at(-1); A.step(`Largest dot product ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two negatives together', '4 and 3 numbers', () => run([2, 1, -2, 5], [3, 0, -6]));
A.scenario('Only negative products', '2 and 2 numbers', () => run([-1, -1], [1, 1]));
""",
        ),
    ],
)
