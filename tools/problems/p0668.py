"""668. Kth Smallest Number in Multiplication Table"""

PROBLEM = dict(
    num=668,
    slug='kth-smallest-number-in-multiplication-table',
    title='Kth Smallest Number in Multiplication Table',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
The table has `m` rows and `n` columns with `table[i][j] = i · j`, counted from 1. Return the `k`-th smallest entry.

**Example**
```
m = 3, n = 3, k = 5 → 3   (1, 2, 2, 3, 3, 4, 6, 6, 9)
m = 2, n = 3, k = 6 → 6
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`, `1 <= k <= m · n`
""",
    test=r"""
static MultiplicationTable solution;

TEST(examples) {
    expectEqual(3, solution.findKthNumber(3, 3, 5));
    expectEqual(6, solution.findKthNumber(2, 3, 6));
    expectEqual(1, solution.findKthNumber(1, 1, 1));
    expectEqual(126, solution.findKthNumber(42, 34, 401));
}
""",
    versions=[
        dict(
            name='Merge the rows',
            idea='Every row is sorted; a heap always gives the smallest next entry.',
            approach=r"""
**k-way merge.** Start with the first entry of each row. After taking `i · j`, insert the next entry of the row, `i · (j + 1)`. With up to 900 million entries, this is too slow for the largest inputs.

* Time: **O(k log m)** — one heap operation per entry.
* Space: **O(m)** — one entry per row.
""",
            code=r"""
class MultiplicationTable {
public:
    int findKthNumber(int m, int n, int k) {
        // value, row
        auto nextOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(nextOrder)> next(nextOrder);
        for (int i = 1; i <= m; ++i) next.push({i, i});
        int value = 0;
        while (k-- > 0) {
            std::vector<int> e = next.top();
            next.pop();
            value = e[0];
            e[0] += e[1];
            if (e[0] <= e[1] * n) next.push(e);
        }
        return value;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(m, n, k) {
  const T = [...Array(m)].map((_, i) => [...Array(n)].map((_, j) => (i + 1) * (j + 1))), P = new Array(m).fill(0), H = {}; let v; A.step('One candidate per row.', A.grid('table', T, { hl: Object.fromEntries(P.map((_, i) => [`${i},0`, 'alt'])) })); for (let q = 1; q <= k; q++) { let b = -1; P.forEach((p, i) => { if (p < n && (b < 0 || T[i][p] < T[b][P[b]])) b = i; }); v = T[b][P[b]]; H[`${b},${P[b]}`] = 'sel'; const h = { ...H, [`${b},${P[b]}`]: 'ok' }; P[b]++; P.forEach((p, i) => { if (p < n) h[`${i},${p}`] = 'alt'; }); A.step(`Entry ${q}: ${v} from row ${b + 1}.`, A.grid('table', T, { hl: h })); } A.step(`Entry number ${k} is ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Small table', 'm = 3, n = 3, k = 5', () => run(3, 3, 5));
""",
        ),
        dict(
            name='Search the value',
            idea='For a value, each row tells directly how many of its entries are not larger.',
            approach=r"""
**Binary search on the answer.** Row `i` contains `min(v / i, n)` entries up to `v`. Search the smallest `v` with at least `k` entries up to it. This `v` occurs in the table, because the count only jumps at existing entries.

* Time: **O(m log(m · n))** — one count over the rows per round.
* Space: **O(1)**
""",
            code=r"""
class MultiplicationTable {
public:
    int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int v = std::midpoint(lo, hi), count = 0;
            for (int i = 1; i <= m; ++i) count += std::min(v / i, n);
            if (count >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(m, n, k) {
  const T = [...Array(m)].map((_, i) => [...Array(n)].map((_, j) => (i + 1) * (j + 1))); let l = 1, h = m * n; A.step(`Search entry number ${k}.`, A.grid('table', T)); while (l < h) { const v = (l + h) >> 1, H = {}; let c = 0; T.forEach((r, i) => r.forEach((x, j) => { if (x <= v) { c++; H[`${i},${j}`] = 'ok'; } })); A.step(`${c} entries are at most ${v}: ${c >= k ? 'enough, try less' : 'too few'}.`, A.grid('table', T, { hl: H }), A.vars({ low: l, high: h })); if (c >= k) h = v; else l = v + 1; } A.step(`Entry number ${k} is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Small table', 'm = 3, n = 3, k = 5', () => run(3, 3, 5));
A.scenario('Wider table', 'm = 4, n = 6, k = 17', () => run(4, 6, 17));
""",
        ),
    ],
)
