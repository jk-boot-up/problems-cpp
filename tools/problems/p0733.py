"""733. Flood Fill"""

PROBLEM = dict(
    num=733,
    slug='flood-fill',
    title='Flood Fill',
    diff='Easy',
    topic='Graph General',
    spec=r"""
Starting from pixel `(sr, sc)`, repaint it and every 4-directionally connected pixel of the same original colour with `color`. Return the image.

**Example**
```
image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2 → [[2,2,2],[2,2,0],[2,0,1]]
```

**Constraints**
* `1 <= m, n <= 50`
""",
    test=r"""
static FloodFill solution;

TEST(examples) {
    expectEqual({{2, 2, 2}, {2, 2, 0}, {2, 0, 1}}, solution.floodFill({{1, 1, 1}, {1, 1, 0}, {1, 0, 1}}, 1, 1, 2));
    expectEqual({{0, 0, 0}, {0, 0, 0}}, solution.floodFill({{0, 0, 0}, {0, 0, 0}}, 0, 0, 0));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Color the cell and call the method for its four neighbours.',
            approach=r"""
**Depth-first search.** A call ends outside of the image or at a different color. Painting is also the mark for visited cells, so the new color must differ from the old one; otherwise, the search would never end.

* Time: **O(m · n)** — each cell is painted at most once.
* Space: **O(m · n)** — recursion depth; large images can overflow the call stack.
""",
            code=r"""
class FloodFill {
public:
    std::vector<std::vector<int>> floodFill(std::vector<std::vector<int>> image, int sr, int sc, int color) {
        if (image[sr][sc] != color) fill(image, sr, sc, image[sr][sc], color);
        return image;
    }

private:
    void fill(std::vector<std::vector<int>>& image, int r, int c, int old, int color) {
        if (r < 0 || c < 0 || r == std::ssize(image) || c == std::ssize(image[0]) || image[r][c] != old) return;
        image[r][c] = color;
        fill(image, r - 1, c, old, color);
        fill(image, r + 1, c, old, color);
        fill(image, r, c - 1, old, color);
        fill(image, r, c + 1, old, color);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(G, sr, sc, k) {
  G = G.map(r => r.slice()); const o = G[sr][sc]; A.step(`Replace ${o} by ${k}, beginning at (${sr}, ${sc}).`, A.grid('image', G, { hl: { [`${sr},${sc}`]: 'cur' } })); if (o === k) { A.step('The color is already right: stop at once.', A.grid('image', G)); A.step('Nothing changes.', A.vars({ painted: 0 })); A.step('Done.', A.grid('Result', G)); return; } let d = 0, m = 0; const D = {}; const f = (r, c) => { if (G[r]?.[c] !== o) return; d++; m = Math.max(m, d); G[r][c] = k; D[`${r},${c}`] = 'ok'; A.step(`Paint (${r}, ${c}).`, A.grid('image', G, { hl: { ...D, [`${r},${c}`]: 'cur' } }), A.vars({ depth: d })); f(r - 1, c); f(r + 1, c); f(r, c - 1); f(r, c + 1); d--; }; f(sr, sc); A.step(`Painted; the deepest call was at depth ${m}.`, A.grid('Result', G, { hl: D }));
}
A.scenario('Connected area', 'start (1, 1), color 2', () => run([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2));
A.scenario('Same color', 'start (0, 0), color 0', () => run([[0, 0], [0, 0]], 0, 0, 0));
""",
        ),
        dict(
            name='Iterative DFS',
            idea='DFS from the start pixel, repainting every connected pixel that has the original colour.',
            approach=r"""
**DFS with a stack.** If the start already has the new colour, nothing changes (and we avoid looping). Otherwise paint pixels as they are
pushed and spread to same-coloured neighbours.

* Time: **O(m·n)** — each pixel at most once.
* Space: **O(m·n)** — the stack.
""",
            code=r"""
class FloodFill {
public:
    std::vector<std::vector<int>> floodFill(std::vector<std::vector<int>> image, int sr, int sc, int color) {
        int old = image[sr][sc];
        if (old == color) return image;
        int m = std::ssize(image), n = std::ssize(image[0]);
        std::stack<std::vector<int>> stack;
        stack.push({sr, sc});
        image[sr][sc] = color;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> p = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r >= 0 && r < m && c >= 0 && c < n && image[r][c] == old) {
                    image[r][c] = color;
                    stack.push({r, c});
                }
            }
        }
        return image;
    }
};
""",
            trace=r"""
function run(img, sr, sc, color) {
  const g = img.map(r => r.slice()), old = g[sr][sc], m = g.length, n = g[0].length, st = [[sr, sc]];
  g[sr][sc] = color;
  A.step(`Repaint (${sr},${sc}) from ${old} to ${color} and spread to neighbours that were ${old}.`, A.grid('image', g, { hl: { [`${sr},${sc}`]: 'cur' } }));
  while (st.length) {
    const [r, c] = st.pop(), painted = [];
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = r + dr, b = c + dc; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] === old) { g[a][b] = color; st.push([a, b]); painted.push(`${a},${b}`); } }
    if (painted.length) A.step(`From (${r},${c}), paint ${painted.length} neighbour${painted.length > 1 ? 's' : ''}.`, A.grid('image', g, { hl: { [`${r},${c}`]: 'sel', ...Object.fromEntries(painted.map(p => [p, 'ok'])) } }));
  }
  A.step('Nothing left to paint.', A.grid('image', g));
}
A.scenario('Classic', 'image = [[1,1,1],[1,1,0],[1,0,1]], start (1,1)', () => run([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2));
""",
        ),
    ],
)
