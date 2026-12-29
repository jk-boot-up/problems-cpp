"""840. Magic Squares In Grid"""

PROBLEM = dict(
    num=840,
    slug='magic-squares-in-grid',
    title='Magic Squares In Grid',
    diff='Medium',
    topic='Matrix',
    spec=r"""
A 3 × 3 magic square contains the numbers 1 to 9 once each, and all rows, columns and both diagonals have the same sum. Return how many 3 × 3 parts of the grid are magic squares. The grid can also contain other numbers from 0 to 15.

**Example**
```
[[4,3,8,4],[9,5,1,9],[2,7,6,2]] → 1
[[8]]                           → 0
```

**Constraints**
* up to `10 × 10` numbers
""",
    test=r"""
static MagicSquares solution;

TEST(examples) {
    expectEqual(1, solution.numMagicSquaresInside({{4, 3, 8, 4}, {9, 5, 1, 9}, {2, 7, 6, 2}}));
    expectEqual(0, solution.numMagicSquaresInside({{8}}));
    expectEqual(0, solution.numMagicSquaresInside({{5, 5, 5}, {5, 5, 5}, {5, 5, 5}}));
    expectEqual(1, solution.numMagicSquaresInside({{8, 1, 6}, {3, 5, 7}, {4, 9, 2}}));
    expectEqual(0, solution.numMagicSquaresInside({{1, 8, 3}, {6, 5, 4}, {7, 2, 9}}));
}
""",
    versions=[
        dict(
            name='Check the definition',
            idea='Test the numbers and all eight sums for each part.',
            approach=r"""
**Direct test.** A bitmask makes sure that 1 to 9 occur once each. Then all rows, columns and diagonals must have the sum 15, because the total is 45.

* Time: **O(m · n)** — a constant number of steps for each part.
* Space: **O(1)**
""",
            code=r"""
class MagicSquares {
public:
    int numMagicSquaresInside(const std::vector<std::vector<int>>& grid) {
        int count = 0;
        for (int r = 0; r + 2 < std::ssize(grid); ++r)
            for (int c = 0; c + 2 < std::ssize(grid[0]); ++c)
                if (isMagic(grid, r, c)) ++count;
        return count;
    }

private:
    bool isMagic(const std::vector<std::vector<int>>& g, int r, int c) {
        int seen = 0, diagonal = 0, other = 0;
        for (int i = 0; i < 3; ++i) {
            int row = 0, column = 0;
            for (int j = 0; j < 3; ++j) {
                seen |= 1 << g[r + i][c + j];
                row += g[r + i][c + j];
                column += g[r + j][c + i];
            }
            if (row != 15 || column != 15) return false;
            diagonal += g[r + i][c + i];
            other += g[r + i][c + 2 - i];
        }
        return seen == 0b1111111110 && diagonal == 15 && other == 15;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(G) {
  let n = 0; const T = [0, 1, 2], L = [...T.map(i => [`row ${i}`, T.map(j => [i, j])]), ...T.map(i => [`column ${i}`, T.map(j => [j, i])]), ['diagonal', T.map(i => [i, i])], ['other diagonal', T.map(i => [i, 2 - i])]]; A.step('All eight sums must be 15.', A.grid('grid', G)); for (let r = 0; r + 2 < G.length; r++) for (let c = 0; c + 2 < G[0].length; c++) { const V = T.flatMap(i => T.map(j => G[r + i][c + j])), d = new Set(V).size === 9 && V.every(x => x > 0 && x < 10); A.step(`Part at row ${r}, column ${c}: ${d ? 'contains 1 to 9' : 'does not contain exactly 1 to 9'}.`, A.grid('grid', G, { hl: Object.fromEntries(T.flatMap(i => T.map(j => [`${r + i},${c + j}`, d ? 'ok' : 'bad']))) })); if (!d) continue; let o = true; for (const [t, P] of L) { const s = P.reduce((x, [i, j]) => x + G[r + i][c + j], 0); o &&= s === 15; A.step(`Sum of ${t}: ${s}.`, A.grid('grid', G, { hl: Object.fromEntries(P.map(([i, j]) => [`${r + i},${c + j}`, s === 15 ? 'ok' : 'bad'])) })); if (!o) break; } if (o) n++; } A.step(`${n} magic square${n === 1 ? '' : 's'}.`, A.text('Result', n, n ? 'ok' : 'bad'));
}
A.scenario('One of two parts', '3 × 4', () => run([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]));
""",
        ),
        dict(
            name='Known ring around the 5',
            idea='All 3 × 3 magic squares are rotations or reflections of one, so the ring around the center is always the same cycle.',
            approach=r"""
**Use the structure.** The center must be 5 and the corners are even. Read clockwise around the center, the numbers form the cycle `8 1 6 7 2 9 4 3`, or the same backwards. So take the ring as a text and search it in the doubled cycle, in both directions. An odd start would mean odd corners, so the ring begins with a corner that must be even.

* Time: **O(m · n)** — a constant number of steps for each part.
* Space: **O(1)**
""",
            code=r"""
class MagicSquares {
    inline static const std::string CYCLE = "8167294381672943";
    inline static const std::string BACKWARDS = "3492761834927618";
    inline static const std::vector<std::vector<int>> RING = {{0, 0}, {0, 1}, {0, 2}, {1, 2},
                                                              {2, 2}, {2, 1}, {2, 0}, {1, 0}};

public:
    int numMagicSquaresInside(const std::vector<std::vector<int>>& grid) {
        int count = 0;
        for (int r = 0; r + 2 < std::ssize(grid); ++r) {
            for (int c = 0; c + 2 < std::ssize(grid[0]); ++c) {
                if (grid[r + 1][c + 1] != 5 || grid[r][c] % 2 == 1) continue;
                std::string ring;
                for (const std::vector<int>& d : RING) ring += std::to_string(grid[r + d[0]][c + d[1]]);
                if (std::ssize(ring) == 8 &&
                    (CYCLE.find(ring) != std::string::npos || BACKWARDS.find(ring) != std::string::npos))
                    ++count;
            }
        }
        return count;
    }
};
""",
            trace=r"""
function run(G) {
  const C = '8167294381672943', B = [...C].reverse().join(''), K = [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 1], [2, 0], [1, 0]]; let n = 0; A.step('The ring of every magic square is part of this doubled cycle.', A.grid('grid', G), A.chars('cycle', C)); for (let r = 0; r + 2 < G.length; r++) for (let c = 0; c + 2 < G[0].length; c++) { const h = k => Object.fromEntries([...K, [1, 1]].map(d => [`${r + d[0]},${c + d[1]}`, k])), m = G[r + 1][c + 1]; if (m !== 5) { A.step(`Center ${m} is not 5.`, A.grid('grid', G, { hl: { ...h('sel'), [`${r + 1},${c + 1}`]: 'bad' } })); continue; } const s = K.map(d => G[r + d[0]][c + d[1]]).join(''), f = C.includes(s), b = B.includes(s), o = s.length === 8 && G[r][c] % 2 === 0 && (f || b); if (o) n++; const i = f ? C.indexOf(s) : B.indexOf(s); A.step(`Center 5, ring ${s}: ${o ? `found ${f ? 'forwards' : 'backwards'}` : 'not in the cycle'}.`, A.grid('grid', G, { hl: h(o ? 'ok' : 'bad') }), A.chars(f || !o ? 'cycle' : 'cycle backwards', f || !o ? C : B, o ? { range: [i, i + 7] } : {}), A.vars({ count: n })); } A.step('All parts were tested.', A.vars({ count: n })); A.step(`${n} magic square${n === 1 ? '' : 's'}.`, A.text('Result', n, n ? 'ok' : 'bad'));
}
A.scenario('One of two parts', '3 × 4', () => run([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]));
A.scenario('Backwards', '4 × 4', () => run([[8, 1, 6, 3], [3, 5, 7, 2], [4, 9, 2, 5], [5, 5, 5, 1]]));
""",
        ),
    ],
)
