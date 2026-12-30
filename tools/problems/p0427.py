"""427. Construct Quad-Tree"""

PROBLEM = dict(
    num=427,
    slug='construct-quad-tree',
    title='Construct Quad-Tree',
    diff='Medium',
    topic='Divide & Conquer',
    spec=r"""
Given an `n × n` grid of `0`s and `1`s (`n` a power of two), build its **quad tree**. Each node has `val`, `isLeaf` and four children
(`topLeft`, `topRight`, `bottomLeft`, `bottomRight`). A uniform region is a leaf whose `val` is that value; any other region is an
internal node (its `val` may be anything) whose four children represent its four equal quadrants.

**Example**
```
Input:  grid = [[0,1],[1,0]]
Output: an internal node with four leaves 0, 1, 1, 0
```

**Constraints**
* `n == 2^x` with `0 <= x <= 6`
""",
    test=r"""
static ConstructQuadTree solution;

/** Serializes like LeetCode: [isLeaf, val] per node in level order. Frees the tree on the way. */
static std::vector<std::string> serialize(ConstructQuadTree::Node* root) {
    std::vector<std::string> out;
    std::queue<ConstructQuadTree::Node*> queue;
    queue.push(root);
    while (!queue.empty()) {
        ConstructQuadTree::Node* n = queue.front();
        queue.pop();
        out.push_back(n->isLeaf ? (n->val ? "[1,1]" : "[1,0]") : "[0,*]");
        if (!n->isLeaf) {
            for (ConstructQuadTree::Node* child : {n->topLeft, n->topRight, n->bottomLeft, n->bottomRight})
                queue.push(child);
        }
        delete n;
    }
    return out;
}

TEST(checkerboard) {
    expectEqual({"[0,*]", "[1,0]", "[1,1]", "[1,1]", "[1,0]"}, serialize(solution.construct({{0, 1}, {1, 0}})));
}

TEST(uniform) { expectEqual({"[1,1]"}, serialize(solution.construct({{1, 1}, {1, 1}}))); }

TEST(mixed) {
    expectEqual({"[0,*]", "[1,1]", "[1,0]", "[1,1]", "[1,1]"},
                serialize(solution.construct({{1, 1, 0, 0}, {1, 1, 0, 0}, {1, 1, 1, 1}, {1, 1, 1, 1}})));
}
""",
    versions=[
        dict(
            name='Test each square first',
            idea='Read the whole square; divide it only if it contains both values.',
            approach=r"""
**From large to small.** A square with equal cells becomes a leaf at once. Otherwise, split it into four quarters. The cells of a mixed square are read again on each deeper level.

* Time: **O(n² log n)** — each of the `log n` levels reads up to `n²` cells.
* Space: **O(log n)** — recursion depth, besides the tree.
""",
            code=r"""
class ConstructQuadTree {
public:
    /** Quad tree node. */
    struct Node {
        bool val;
        bool isLeaf;
        Node* topLeft = nullptr;
        Node* topRight = nullptr;
        Node* bottomLeft = nullptr;
        Node* bottomRight = nullptr;
    };

    Node* construct(const std::vector<std::vector<int>>& grid) { return build(grid, 0, 0, std::ssize(grid)); }

private:
    Node* build(const std::vector<std::vector<int>>& grid, int r, int c, int size) {
        if (uniform(grid, r, c, size)) return new Node{grid[r][c] == 1, true};
        int h = size / 2;
        return new Node{true,
                        false,
                        build(grid, r, c, h),
                        build(grid, r, c + h, h),
                        build(grid, r + h, c, h),
                        build(grid, r + h, c + h, h)};
    }

    bool uniform(const std::vector<std::vector<int>>& grid, int r, int c, int size) {
        for (int i = r; i < r + size; ++i)
            for (int j = c; j < c + size; ++j)
                if (grid[i][j] != grid[r][c]) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='logn',
            trace=r"""
function run(G) {
  const R = { t: null }; let l = 0; A.step('Begin with the whole grid.', A.grid('grid', G)); const D = {}; const f = (r, c, s, w) => { const H = {}; let u = true; for (let i = r; i < r + s; i++) for (let j = c; j < c + s; j++) { H[`${i},${j}`] = 'cur'; if (G[i][j] !== G[r][c]) u = false; } if (u) { l++; Object.keys(H).forEach(k => (D[k] = G[r][c] ? 'ok' : 'alt')); } A.step(`${w}, ${s} × ${s}: ${u ? `only ${G[r][c]}, a leaf` : 'both values, divide it'}.`, A.grid('grid', G, { hl: u ? { ...D } : { ...D, ...H } }), A.vars({ leaves: l })); if (u) return; const h = s / 2; f(r, c, h, 'Top left'); f(r, c + h, h, 'Top right'); f(r + h, c, h, 'Bottom left'); f(r + h, c + h, h, 'Bottom right'); }; f(0, 0, G.length, 'Whole grid'); A.step(`${l} leaves.`, A.grid('Result', G, { hl: D }));
}
A.scenario('One mixed quarter', '4 × 4 grid', () => run([[1, 1, 0, 1], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
""",
        ),
        dict(
            name='Recursive quadrants',
            idea='If a square is uniform it becomes a leaf; otherwise split it into four quadrants and recurse.',
            approach=r"""
**Build bottom-up by recursion.** `build(r, c, size)`: for size 1 return a leaf. Otherwise build the four quadrants; if all four are
leaves with the same value, merge them into one leaf, else return an internal node with those children.

* Time: **O(n²)** — every cell is visited once, and each internal node does O(1) merging work.
* Space: **O(log n)** — the recursion depth (plus the tree itself).
""",
            code=r"""
class ConstructQuadTree {
public:
    /** Quad tree node. */
    struct Node {
        bool val;
        bool isLeaf;
        Node* topLeft = nullptr;
        Node* topRight = nullptr;
        Node* bottomLeft = nullptr;
        Node* bottomRight = nullptr;
    };

    Node* construct(const std::vector<std::vector<int>>& grid) { return build(grid, 0, 0, std::ssize(grid)); }

private:
    Node* build(const std::vector<std::vector<int>>& g, int r, int c, int size) {
        if (size == 1) return new Node{g[r][c] == 1, true};
        int h = size / 2;
        Node *tl = build(g, r, c, h), *tr = build(g, r, c + h, h);
        Node *bl = build(g, r + h, c, h), *br = build(g, r + h, c + h, h);
        if (tl->isLeaf && tr->isLeaf && bl->isLeaf && br->isLeaf && tl->val == tr->val && tr->val == bl->val &&
            bl->val == br->val) {
            const bool val = tl->val;
            for (Node* child : {tl, tr, bl, br}) delete child;  // one leaf replaces the four
            return new Node{val, true};
        }
        return new Node{true, false, tl, tr, bl, br};
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, leaves = [];
  const view = (msg, r, c, s, cls) => A.step(msg, A.grid('grid', g, { hl: leaves.flatMap(([lr, lc, ls, v]) => { const o = []; for (let i = lr; i < lr + ls; i++) for (let j = lc; j < lc + ls; j++) o.push([`${i},${j}`, v ? 'ok' : 'sel']); return o; }).concat(cls ? (() => { const o = []; for (let i = r; i < r + s; i++) for (let j = c; j < c + s; j++) o.push([`${i},${j}`, cls]); return o; })() : []) }), A.vars({ leaves: leaves.length }));
  view('Uniform squares become leaves. Mixed squares split into four quadrants.');
  (function build(r, c, s) {
    let uniform = true; for (let i = r; i < r + s; i++) for (let j = c; j < c + s; j++) if (g[i][j] !== g[r][c]) uniform = false;
    if (uniform) { leaves.push([r, c, s, g[r][c]]); view(`The ${s} × ${s} square at (${r},${c}) is all ${g[r][c]}: one leaf.`, r, c, s); return; }
    view(`The ${s} × ${s} square at (${r},${c}) is mixed: split it into four ${s / 2} × ${s / 2} quadrants.`, r, c, s, 'cur');
    const h = s / 2; build(r, c, h); build(r, c + h, h); build(r + h, c, h); build(r + h, c + h, h);
  })(0, 0, n);
  A.step(`Done: ${leaves.length} leaves describe the whole grid.`, A.text('Result', `${leaves.length} leaves`, 'ok'));
}
A.scenario('4 × 4 grid', 'two uniform halves and a mixed corner', () => run([[1, 1, 0, 1], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
""",
        ),
    ],
)
