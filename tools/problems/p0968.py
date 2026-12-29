"""968. Binary Tree Cameras"""

PROBLEM = dict(
    num=968,
    slug='binary-tree-cameras',
    title='Binary Tree Cameras',
    diff='Hard',
    topic='Binary Tree DFS',
    spec=r"""
A camera on a node monitors that node, its parent and its children. Return the minimum number of cameras that monitor the whole tree.

**Example**
```
[0,0,null,0,0]                  → 1
[0,0,null,0,null,0,null,null,0] → 2
```

**Constraints**
* `1 <= number of nodes <= 1000`, every value is 0
""",
    test=r"""
static BinaryTreeCameras solution;

TEST(examples) {
    expectEqual(1, solution.minCameraCover(TreeNode::of({0, 0, null, 0, 0})));
    expectEqual(2, solution.minCameraCover(TreeNode::of({0, 0, null, 0, null, 0, null, null, 0})));
    expectEqual(1, solution.minCameraCover(TreeNode::of({0})));
    expectEqual(2, solution.minCameraCover(TreeNode::of({0, 0, 0, 0, 0, 0, 0})));
}
""",
    versions=[
        dict(
            name='Tree DP with three costs',
            idea='For every node compute the cheapest cost with a camera here, covered without one, and left for the parent.',
            approach=r"""
**Let the numbers decide.** For each subtree compute `cam` (camera at its root), `cov` (root covered from below) and `open` (everything below covered, root not).
`cam = 1 + min of all states of both children`; `open = cov(left) + cov(right)`; `cov` needs at least one child with a camera while the other is
itself covered or a camera. The answer is `min(cam, cov)` at the root.

* Time: **O(n)** — constant work per node.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class BinaryTreeCameras {
    static constexpr int INF = 1'000'000;

public:
    int minCameraCover(TreeNode* root) {
        std::vector<int> r = solve(root);
        return std::min(r[0], r[1]);
    }

private:
    /** Returns {camera here, covered by a child, not covered yet}. */
    std::vector<int> solve(TreeNode* node) {
        if (node == nullptr) return {INF, 0, 0};
        std::vector<int> l = solve(node->left);
        std::vector<int> r = solve(node->right);
        int leftSafe = std::min(l[0], l[1]), rightSafe = std::min(r[0], r[1]);
        int camera = 1 + std::min(leftSafe, l[2]) + std::min(rightSafe, r[2]);
        int covered = std::min(l[0] + rightSafe, r[0] + leftSafe);
        return {std::min(camera, INF), std::min(covered, INF), l[1] + r[1]};
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}, I = 99, s = x => x >= I ? '∞' : x; (function nm(n, c) { if (!n) return; n.val = c.n++; nm(n.left, c); nm(n.right, c); })(root, { n: 1 });
  A.step('Each node reports three costs: camera here, covered by a child, or still open.', A.tree('tree (nodes numbered)', root));
  const R = (function f(n) { if (!n) return [I, 0, 0]; const l = f(n.left), r = f(n.right), ls = Math.min(l[0], l[1]), rs = Math.min(r[0], r[1]), v = [1 + Math.min(ls, l[2]) + Math.min(rs, r[2]), Math.min(l[0] + rs, r[0] + ls), l[1] + r[1]].map(x => Math.min(x, I)); hl[n.id] = 'cur'; A.step(`Node ${n.val}: camera ${s(v[0])}, covered ${s(v[1])}, open ${s(v[2])}.`, A.tree('tree (nodes numbered)', root, { hl }), A.vars({ camera: s(v[0]), covered: s(v[1]), open: s(v[2]) })); hl[n.id] = 'ok'; return v; })(root);
  A.step(`The root must be safe: min(${s(R[0])}, ${s(R[1])}) = ${Math.min(R[0], R[1])}.`, A.text('Result', Math.min(R[0], R[1]), 'ok'));
}
A.scenario('One is enough', '[0,0,null,0,0]', () => run([0, 0, null, 0, 0]));
A.scenario('Full tree', '7 nodes', () => run([0, 0, 0, 0, 0, 0, 0]));
""",
        ),
        dict(
            name='Greedy from the leaves',
            idea='Never put a camera on a leaf: its parent sees more. Work bottom-up and place a camera only when a child is uncovered.',
            approach=r"""
**Three states.** In post-order each node reports: *uncovered*, *has a camera* or *covered*. If a child is uncovered, this node must take a camera. Otherwise, if
a child has a camera, this node is covered. Otherwise it stays uncovered and leaves the job to its parent. An uncovered root needs one more
camera. A missing child counts as covered.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class BinaryTreeCameras {
    static constexpr int UNCOVERED = 0;
    static constexpr int CAMERA = 1;
    static constexpr int COVERED = 2;
    int cameras = 0;

public:
    int minCameraCover(TreeNode* root) {
        cameras = 0;
        if (state(root) == UNCOVERED) ++cameras;
        return cameras;
    }

private:
    int state(TreeNode* node) {
        if (node == nullptr) return COVERED;
        int left = state(node->left), right = state(node->right);
        if (left == UNCOVERED || right == UNCOVERED) {
            ++cameras;
            return CAMERA;
        }
        return left == CAMERA || right == CAMERA ? COVERED : UNCOVERED;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let cams = 0; const V = () => [A.tree('tree (blue = camera, green = covered)', root, { hl }), A.vars({ cameras: cams })];
  A.step('Work from the leaves up. A leaf waits for its parent to cover it.', V());
  const st = (function f(n) { if (!n) return 2; const l = f(n.left), r = f(n.right); if (!l || !r) { cams++; n.val = '📷'; hl[n.id] = 'cur'; for (const c of [n.left, n.right]) if (c && hl[c.id] === 'bad') hl[c.id] = 'ok'; A.step('A child is uncovered: put a camera here.', V()); return 1; } if (l === 1 || r === 1) { hl[n.id] = 'ok'; A.step('A child has a camera, so this node is covered.', V()); return 2; } hl[n.id] = 'bad'; A.step('Nothing covers this node yet. Leave it to the parent.', V()); return 0; })(root);
  if (!st) { cams++; root.val = '📷'; hl[root.id] = 'cur'; A.step('The root has no parent, so it needs its own camera.', V()); }
  A.step(`${cams} camera${cams === 1 ? '' : 's'} cover the tree.`, A.text('Result', cams, 'ok'));
}
A.scenario('One is enough', '[0,0,null,0,0]', () => run([0, 0, null, 0, 0]));
A.scenario('A long chain', 'two cameras', () => run([0, 0, null, 0, null, 0, null, null, 0]));
A.scenario('Full tree', '7 nodes', () => run([0, 0, 0, 0, 0, 0, 0]));
""",
        ),
    ],
)
