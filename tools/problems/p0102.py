"""102. Binary Tree Level Order Traversal"""

PROBLEM = dict(
    num=102,
    slug='binary-tree-level-order-traversal',
    title='Binary Tree Level Order Traversal',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
Return the level-order traversal of a binary tree's values: left to right, level by level, as a list of lists.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Constraints**
* `0 <= n <= 2000`
""",
    test=r"""
static LevelOrderTraversal solution;

TEST(example) {
    expectEqual({{3}, {9, 20}, {15, 7}}, solution.levelOrder(TreeNode::of({3, 9, 20, null, null, 15, 7})));
}

TEST(empty) { expectEqual({}, solution.levelOrder(nullptr)); }
""",
    versions=[
        dict(
            name='Recursion with depth',
            idea='Pass the depth along and append each value to the list of its level.',
            approach=r"""
**Depth-first search.** The left subtree is visited before the right one, so the values of each level arrive from left to right. If a depth is reached for the first time, a new list is created.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — recursion depth, up to `n` for a chain.
""",
            code=r"""
class LevelOrderTraversal {
public:
    std::vector<std::vector<int>> levelOrder(TreeNode* root) {
        std::vector<std::vector<int>> levels;
        collect(root, 0, levels);
        return levels;
    }

private:
    void collect(TreeNode* node, int depth, std::vector<std::vector<int>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.emplace_back();
        levels[depth].push_back(node->val);
        collect(node->left, depth + 1, levels);
        collect(node->right, depth + 1, levels);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = [], D = {}; const M = () => A.map('levels', Object.fromEntries(L.map((l, i) => [i, l.join(', ')]))); A.step('Begin at the root with depth 0.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; const n = !L[d]; (L[d] ??= []).push(x.val); A.step(`${x.val} has depth ${d}${n ? ': open a new list' : ''}.`, A.tree('tree', R, { hl: { ...D, [x.id]: 'cur' } }), M()); D[x.id] = 'ok'; f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('All levels are complete.', A.arr('Result', L.map(l => `[${l}]`), { noIdx: true }));
}
A.scenario('Three levels', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Uneven depth', '[1,2,3,4,null,null,null,5]', () => run([1, 2, 3, 4, null, null, null, 5]));
""",
        ),
        dict(
            name='Queue, level by level',
            idea='A queue visits nodes in level order; cut it into levels by processing exactly the current queue size each round.',
            approach=r"""
**BFS.** Each round, remember `size = queue.size()`; pop exactly `size` nodes into one list and enqueue their children.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — the widest level (plus the output).
""",
            code=r"""
class LevelOrderTraversal {
public:
    std::vector<std::vector<int>> levelOrder(TreeNode* root) {
        std::vector<std::vector<int>> out;
        if (root == nullptr) return out;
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
            out.push_back(std::move(level));
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {}; let q = [root];
  A.step('Start with the root in the queue.', A.tree('tree', root), A.arr('queue', [root.val]));
  while (q.length) {
    out.push(q.map(n => n.val));
    q.forEach(n => (hl[n.id] = 'cur'));
    const nextQ = q.flatMap(n => [n.left, n.right].filter(Boolean));
    A.step(`The queue holds exactly one level: [${out[out.length - 1]}]. Pop them all and queue their children: [${nextQ.map(n => n.val)}].`, A.tree('tree', root, { hl }), A.arr('levels', out.map(l => `[${l}]`), { hl: { [out.length - 1]: 'ok' } }), A.arr('next queue', nextQ.map(n => n.val)));
    q.forEach(n => (hl[n.id] = 'ok'));
    q = nextQ;
  }
  A.step(`Level order: ${JSON.stringify(out)}.`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Classic', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
""",
        ),
    ],
)
