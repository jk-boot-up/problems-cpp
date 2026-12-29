"""107. Binary Tree Level Order Traversal II"""

PROBLEM = dict(
    num=107,
    slug='binary-tree-level-order-traversal-ii',
    title='Binary Tree Level Order Traversal II',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
Return the level-order traversal from the **bottom** level up (each level left to right).

**Example**
```
[3,9,20,null,null,15,7] → [[15,7],[9,20],[3]]
```

**Constraints**
* `0 <= n <= 2000`
""",
    test=r"""
static LevelOrderBottom solution;

TEST(examples) {
    expectEqual({{15, 7}, {9, 20}, {3}}, solution.levelOrderBottom(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual({}, solution.levelOrderBottom(nullptr));
}
""",
    versions=[
        dict(
            name='BFS, prepend levels',
            idea='A normal level-order traversal, adding each level to the front of the result.',
            approach=r"""
**BFS + push_front.** Collect each level as usual and insert it at the front of a `std::deque`.

* Time: **O(n)** — each node once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class LevelOrderBottom {
public:
    std::vector<std::vector<int>> levelOrderBottom(TreeNode* root) {
        std::deque<std::vector<int>> out;
        if (root == nullptr) return {};
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            std::vector<int> level;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                level.push_back(n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.push_front(level);
        }
        return {out.begin(), out.end()};
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {}; let q = [root];
  while (q.length) { out.unshift(q.map(n => n.val)); q.forEach(n => (hl[n.id] = 'ok')); A.step(`Level [${q.map(n => n.val)}] goes to the front of the result.`, A.tree('tree', root, { hl }), A.arr('result (bottom up)', out.map(l => `[${l}]`), { hl: { 0: 'ok' } })); q = q.flatMap(n => [n.left, n.right].filter(Boolean)); }
}
A.scenario('Classic', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
""",
        ),
        dict(
            name='Depth-first search',
            idea='Add each node to the list of its depth and reverse the levels at the end.',
            approach=r"""
**Recursion.** Visiting the left child first keeps the order inside a level. The first node of a level creates its list.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`, besides the result.
""",
            code=r"""
class LevelOrderBottom {
public:
    std::vector<std::vector<int>> levelOrderBottom(TreeNode* root) {
        std::vector<std::vector<int>> levels;
        visit(root, 0, levels);
        std::reverse(levels.begin(), levels.end());
        return levels;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<std::vector<int>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.emplace_back();
        levels[depth].push_back(node->val);
        visit(node->left, depth + 1, levels);
        visit(node->right, depth + 1, levels);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = []; const W = () => L.map((l, i) => A.arr(`level ${i}`, l, { noIdx: true })); A.step('One list per level.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; if (d === L.length) L.push([]); L[d].push(x.val); A.step(`${x.val} belongs to level ${d}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), W()); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('Reverse the order of the levels.', L.map((l, i) => A.arr(`level ${i}`, l, { noIdx: true })).reverse());
}
A.scenario('Three levels', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Left side is deeper', '[1,2,3,4,null,null,null,5]', () => run([1, 2, 3, 4, null, null, null, 5]));
""",
        ),
    ],
)
