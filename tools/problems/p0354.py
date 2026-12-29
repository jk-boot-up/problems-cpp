"""354. Russian Doll Envelopes"""

PROBLEM = dict(
    num=354,
    slug='russian-doll-envelopes',
    title='Russian Doll Envelopes',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
`envelopes[i] = [w, h]`. One envelope fits into another only if both its width and its height are strictly smaller (no rotation). Return the most
envelopes that can be nested.

**Example**
```
[[5,4],[6,4],[6,7],[2,3]] → 3   ([2,3] → [5,4] → [6,7])
[[1,1],[1,1],[1,1]]       → 1
```

**Constraints**
* `1 <= envelopes.length <= 10^5`
""",
    test=r"""
static RussianDollEnvelopes solution;

TEST(examples) {
    expectEqual(3, solution.maxEnvelopes({{5, 4}, {6, 4}, {6, 7}, {2, 3}}));
    expectEqual(1, solution.maxEnvelopes({{1, 1}, {1, 1}, {1, 1}}));
    expectEqual(5, solution.maxEnvelopes(
                       {{2, 100}, {3, 200}, {4, 300}, {5, 500}, {5, 400}, {5, 250}, {6, 370}, {6, 360}, {7, 380}}));
    expectEqual(1, solution.maxEnvelopes({{4, 5}, {4, 6}, {4, 7}}));
}
""",
    versions=[
        dict(
            name='Quadratic DP',
            idea='Sort by width; the longest nest ending at an envelope extends the best one that fits inside it.',
            approach=r"""
**Check all smaller ones.** After sorting by width, `dp[i] = 1 + max(dp[j])` over earlier envelopes `j` that are strictly smaller in both dimensions.

* Time: **O(n²)** — every pair.
* Space: **O(n)** — one value per envelope.
""",
            code=r"""
class RussianDollEnvelopes {
public:
    int maxEnvelopes(const std::vector<std::vector<int>>& envelopes) {
        std::vector<std::vector<int>> e = envelopes;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> dp(e.size());
        int best = 0;
        for (int i = 0; i < std::ssize(e); ++i) {
            for (int j = 0; j < i; ++j)
                if (e[j][0] < e[i][0] && e[j][1] < e[i][1]) dp[i] = std::max(dp[i], dp[j]);
            best = std::max(best, ++dp[i]);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(env) {
  const e = env.slice().sort((a, b) => a[0] - b[0]), L = e.map(x => `${x[0]}×${x[1]}`), dp = [];
  A.step('Sort by width. dp[i] is the deepest nest whose outer envelope is i.', A.arr('envelopes', L));
  e.forEach((x, i) => { const fit = e.map((y, j) => j).filter(j => j < i && e[j][0] < x[0] && e[j][1] < x[1]); dp.push(1 + Math.max(0, ...fit.map(j => dp[j]))); A.step(`${L[i]} can hold ${fit.length ? fit.map(j => L[j]).join(', ') : 'none of the earlier ones'}: depth ${dp[i]}.`, A.arr('envelopes', L, { hl: { ...Object.fromEntries(fit.map(j => [j, 'sel'])), [i]: 'cur' } }), A.arr('dp', dp, { hl: { [i]: 'ok' } })); });
  A.step(`Deepest nest: ${Math.max(...dp)}.`, A.text('Result', Math.max(...dp), 'ok'));
}
A.scenario('LeetCode example', '4 envelopes', () => run([[5, 4], [6, 4], [6, 7], [2, 3]]));
""",
        ),
        dict(
            name='Sort, then longest increasing subsequence',
            idea='Sort by width, and by falling height for equal widths; the answer is the longest increasing run of heights.',
            approach=r"""
**Reduce to one dimension.** After sorting by width, only heights matter. Envelopes of equal width must not nest, and listing their heights in *descending* order
makes that impossible in an increasing subsequence. Then run the classic LIS: `tails[k]` is the smallest height that ends a chain of length `k + 1`,
and each height replaces the first tail that is not smaller.

* Time: **O(n log n)** — sorting, then a binary search each.
* Space: **O(n)** — the tails.
""",
            code=r"""
class RussianDollEnvelopes {
public:
    int maxEnvelopes(const std::vector<std::vector<int>>& envelopes) {
        std::vector<std::vector<int>> e = envelopes;
        std::sort(e.begin(), e.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] > b[1];
        });
        std::vector<int> tails;  // tails[i]: smallest height that ends an increasing run of length i + 1
        for (const std::vector<int>& x : e) {
            auto at = std::lower_bound(tails.begin(), tails.end(), x[1]);
            if (at == tails.end()) tails.push_back(x[1]);
            else *at = x[1];
        }
        return std::ssize(tails);
    }
};
""",
            trace=r"""
function run(env) {
  const e = env.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]), L = e.map(x => `${x[0]}×${x[1]}`), t = [];
  A.step('Sort by width; equal widths go from tall to short so that they cannot nest.', A.arr('envelopes', L), A.arr('heights', e.map(x => x[1])));
  e.forEach((x, i) => { let k = t.findIndex(v => v >= x[1]); const add = k < 0; if (add) k = t.length; const old = t[k]; t[k] = x[1]; A.step(add ? `Height ${x[1]} is larger than every tail: the longest chain grows to ${t.length}.` : `Height ${x[1]} replaces ${old}: chains of length ${k + 1} can now end lower.`, A.arr('envelopes', L, { hl: { [i]: 'cur' } }), A.arr('tails', t, { hl: { [k]: add ? 'ok' : 'sel' } })); });
  A.step(`At most ${t.length} envelopes nest.`, A.text('Result', t.length, 'ok'));
}
A.scenario('LeetCode example', '4 envelopes', () => run([[5, 4], [6, 4], [6, 7], [2, 3]]));
A.scenario('Equal widths', '9 envelopes', () => run([[2, 100], [3, 200], [4, 300], [5, 500], [5, 400], [5, 250], [6, 370], [6, 360], [7, 380]]));
""",
        ),
    ],
)
