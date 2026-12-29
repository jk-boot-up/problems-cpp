"""835. Image Overlap"""

PROBLEM = dict(
    num=835,
    slug='image-overlap',
    title='Image Overlap',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Two binary images have the size `n × n`. Move one of them by any number of cells in both directions, without rotating it; ones that leave the image disappear. Return the largest number of places where both images have a 1.

**Example**
```
[[1,1,0],[0,1,0],[0,1,0]], [[0,0,0],[0,1,1],[0,0,1]] → 3
[[0]], [[0]] → 0
```

**Constraints**
* `1 <= n <= 30`
""",
    test=r"""
static ImageOverlap solution;

TEST(examples) {
    expectEqual(3, solution.largestOverlap({{1, 1, 0}, {0, 1, 0}, {0, 1, 0}}, {{0, 0, 0}, {0, 1, 1}, {0, 0, 1}}));
    expectEqual(1, solution.largestOverlap({{1}}, {{1}}));
    expectEqual(0, solution.largestOverlap({{0}}, {{0}}));
    expectEqual(2, solution.largestOverlap({{1, 0, 0}, {0, 0, 0}, {0, 1, 0}}, {{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
}
""",
    versions=[
        dict(
            name='Move cell by cell',
            idea='Try each translation and compare every cell.',
            approach=r"""
**Brute force.** For each translation, go through all cells that stay inside.

* Time: **O(n⁴)** — about `4n²` translations with up to `n²` cells.
* Space: **O(1)**
""",
            code=r"""
class ImageOverlap {
public:
    int largestOverlap(const std::vector<std::vector<int>>& img1, const std::vector<std::vector<int>>& img2) {
        int n = std::ssize(img1), best = 0;
        for (int dy = -n + 1; dy < n; ++dy) {
            for (int dx = -n + 1; dx < n; ++dx) {
                int overlap = 0;
                for (int r = std::max(0, -dy); r < std::min(n, n - dy); ++r)
                    for (int c = std::max(0, -dx); c < std::min(n, n - dx); ++c)
                        overlap += img1[r][c] & img2[r + dy][c + dx];
                best = std::max(best, overlap);
            }
        }
        return best;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(P, Q) {
  const n = P.length; let m = 0; A.step('Try every translation of the first image.', A.grid('img1', P), A.grid('img2', Q)); for (let dy = 1 - n; dy < n; dy++) for (let dx = 1 - n; dx < n; dx++) { let o = 0; const h = {}, S = P.map(r => r.map(() => '')); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { const y = r + dy, x = c + dx; if (S[y]?.[x] === undefined) continue; S[y][x] = P[r][c]; if (P[r][c] && Q[y][x]) { o++; h[`${y},${x}`] = 'ok'; } } m = Math.max(m, o); A.step(`Rows ${dy}, columns ${dx}: overlap ${o}.`, A.grid('moved img1', S, { hl: h }), A.grid('img2', Q, { hl: h }), A.vars({ best: m })); } A.step(`Largest overlap ${m}.`, A.text('Result', m, m ? 'ok' : 'bad'));
}
A.scenario('One step down and right', '3 × 3', () => run([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]));
""",
        ),
        dict(
            name='Count the difference vectors',
            idea='Each pair of ones asks for one translation; count which one is asked for most.',
            approach=r"""
**Pairs of ones.** To put the 1 at `p` onto the 1 at `q`, the image must move by `q - p`. All pairs with the same vector fit at the same time. This is fast if there are only a few ones.

* Time: **O(n² + k₁ · k₂)** — `k₁` and `k₂` ones; O(n⁴) if the images are full.
* Space: **O(n²)** — the lists of ones and the counters.
""",
            code=r"""
class ImageOverlap {
public:
    int largestOverlap(const std::vector<std::vector<int>>& img1, const std::vector<std::vector<int>>& img2) {
        int n = std::ssize(img1), best = 0;
        std::vector<std::vector<int>> a = ones(img1);
        std::vector<std::vector<int>> b = ones(img2);
        std::vector<std::vector<int>> count(2 * n, std::vector<int>(2 * n));
        for (const std::vector<int>& p : a)
            for (const std::vector<int>& q : b) best = std::max(best, ++count[q[0] - p[0] + n][q[1] - p[1] + n]);
        return best;
    }

private:
    std::vector<std::vector<int>> ones(const std::vector<std::vector<int>>& image) {
        std::vector<std::vector<int>> cells;
        for (int r = 0; r < std::ssize(image); ++r)
            for (int c = 0; c < std::ssize(image); ++c)
                if (image[r][c] == 1) cells.push_back({r, c});
        return cells;
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(P, Q) {
  const O = I => I.flatMap((r, i) => r.flatMap((x, j) => (x ? [[i, j]] : []))), a = O(P), b = O(Q), C = {}; let m = 0; A.step('Collect the ones of both images.', A.grid('img1', P), A.grid('img2', Q)); for (const p of a) for (const q of b) { const k = `${q[0] - p[0]}, ${q[1] - p[1]}`; C[k] = (C[k] || 0) + 1; m = Math.max(m, C[k]); A.step(`From (${p}) to (${q}): move by ${k}.`, A.grid('img1', P, { hl: { [p.join()]: 'cur' } }), A.grid('img2', Q, { hl: { [q.join()]: 'cur' } }), A.map('count of moves', C, { hl: k }), A.vars({ best: m })); } A.step(`Largest overlap ${m}.`, A.text('Result', m, m ? 'ok' : 'bad'));
}
A.scenario('One step down and right', '3 × 3', () => run([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]));
""",
        ),
        dict(
            name='Rows as bitmasks',
            idea='Store each row as an integer; shifting and comparing a whole row then takes one step.',
            approach=r"""
**Bit parallel.** There are `(2n - 1)²` translations. For each one, shift all rows of the first image by `dx` bits, take the row that is `dy` places away, and count the common ones with AND and `std::popcount`. The mask removes bits that leave the image.

* Time: **O(n³)** — `4n²` translations with `n` rows; a row fits into one `int`.
* Space: **O(n)** — one integer per row.
""",
            code=r"""
class ImageOverlap {
public:
    int largestOverlap(const std::vector<std::vector<int>>& img1, const std::vector<std::vector<int>>& img2) {
        int n = std::ssize(img1), mask = (1 << n) - 1, best = 0;
        std::vector<int> a = rows(img1);
        std::vector<int> b = rows(img2);
        for (int dy = -n + 1; dy < n; ++dy) {
            for (int dx = -n + 1; dx < n; ++dx) {
                int overlap = 0;
                for (int r = std::max(0, -dy); r < std::min(n, n - dy); ++r) {
                    int shifted = dx < 0 ? (a[r] << -dx) & mask : a[r] >> dx;
                    overlap += std::popcount(static_cast<unsigned>(shifted & b[r + dy]));
                }
                best = std::max(best, overlap);
            }
        }
        return best;
    }

private:
    std::vector<int> rows(const std::vector<std::vector<int>>& image) {
        std::vector<int> rows(image.size());
        for (int r = 0; r < std::ssize(rows); ++r)
            for (int cell : image[r]) rows[r] = (rows[r] << 1) | cell;
        return rows;
    }
};
""",
            trace=r"""
function run(P, Q) {
  const n = P.length, M = (1 << n) - 1, R = I => I.map(r => parseInt(r.join(''), 2)), a = R(P), b = R(Q), B = x => [...x.toString(2).padStart(n, '0')]; let m = 0; A.step('Each row is a binary number.', A.grid('img1', P), A.grid('img2', Q), A.arr('rows of img1', a), A.arr('rows of img2', b)); for (let dy = 1 - n; dy < n; dy++) for (let dx = 1 - n; dx < n; dx++) { let o = 0; const h = {}, S = [...Array(n)].map(() => 0); for (let r = Math.max(0, -dy); r < Math.min(n, n - dy); r++) { S[r + dy] = dx < 0 ? (a[r] << -dx) & M : a[r] >> dx; B(S[r + dy] & b[r + dy]).forEach((c, i) => { if (c === '1') { o++; h[`${r + dy},${i}`] = 'ok'; } }); } const w = o > m; m = Math.max(m, o); if (o) A.step(`Move by ${dy} row${Math.abs(dy) === 1 ? '' : 's'} and ${dx} column${Math.abs(dx) === 1 ? '' : 's'}: ${o} common one${o > 1 ? 's' : ''}${w ? ', the best so far' : ''}.`, A.grid('moved img1', S.map(B), { hl: h }), A.grid('img2', Q, { hl: h }), A.vars({ best: m })); } A.step(`Largest overlap ${m}.`, A.text('Result', m, m ? 'ok' : 'bad'));
}
A.scenario('One step down and right', '3 × 3', () => run([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]));
A.scenario('Few ones', '3 × 3', () => run([[1, 0, 0], [0, 0, 0], [0, 1, 0]], [[0, 1, 0], [0, 0, 0], [0, 0, 1]]));
""",
        ),
    ],
)
