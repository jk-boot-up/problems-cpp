"""111. Minimum Depth of Binary Tree"""

PROBLEM = dict(
    num=111,
    slug='minimum-depth-of-binary-tree',
    title='Minimum Depth of Binary Tree',
    diff='Easy',
    topic='Binary Tree BFS',
    spec=r"""
Return the **minimum depth** of a binary tree: the number of nodes on the shortest path from the root down to a **leaf** (a node with no
children).

**Example**
```
[3,9,20,null,null,15,7]          → 2
[2,null,3,null,4,null,5,null,6]  → 5
```

**Constraints**
* `0 <= n <= 10^5`
""",
    test=r"""
static MinimumDepth solution;

TEST(examples) {
    expectEqual(2, solution.minDepth(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual(5, solution.minDepth(TreeNode::of({2, null, 3, null, 4, null, 5, null, 6})));
    expectEqual(0, solution.minDepth(nullptr));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='The depth is one more than that of the shallower child.',
            approach=r"""
**Mind missing children.** If one child is missing, only the other side counts, because a node with one child is no leaf. The whole tree is visited, even if a leaf is very close to the root.

* Time: **O(n)** — every node.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class MinimumDepth {
public:
    int minDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        int left = minDepth(root->left), right = minDepth(root->right);
        if (left == 0 || right == 0) return 1 + left + right;
        return 1 + std::min(left, right);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = {}; A.step('Compute the children first.', A.tree('tree', R)); const f = x => { if (!x) return 0; const a = f(x.left), b = f(x.right), d = !a || !b ? 1 + a + b : 1 + Math.min(a, b); A.step(!a && !b ? `${x.val} is a leaf: depth 1.` : !a || !b ? `${x.val} has one child: 1 + ${a + b} = ${d}.` : `${x.val}: 1 + the smaller of ${a} and ${b} = ${d}.`, A.tree('tree', R, { hl: { ...L, [x.id]: 'cur' } }), A.vars({ depth: d })); L[x.id] = 'ok'; return d; }, r = f(R); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Leaf near the root', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Chain', '[2,null,3,null,4]', () => run([2, null, 3, null, 4]));
""",
        ),
        dict(
            name='BFS to the first leaf',
            idea='Breadth-first search stops at the first leaf it meets: that leaf is on the shallowest level.',
            approach=r"""
**Level-order search.** Process the tree level by level; the first leaf found ends the search, so deeper levels are never visited.
(A plain `min(left, right)` recursion is wrong when one child is missing.)

* Time: **O(n)** — in the worst case all nodes are visited, but usually far fewer.
* Space: **O(w)** — the widest level in the queue.
""",
            code=r"""
class MinimumDepth {
public:
    int minDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        std::queue<TreeNode*> queue;
        queue.push(root);
        for (int depth = 1;; ++depth) {
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (n->left == nullptr && n->right == nullptr) return depth;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let q = [root];
  for (let d = 1; q.length; d++) {
    const leaf = q.find(n => !n.left && !n.right);
    q.forEach(n => (hl[n.id] = n === leaf ? 'ok' : 'sel'));
    if (leaf) { A.step(`Level ${d}: ${leaf.val} has no children, so it is a leaf. The minimum depth is ${d}; deeper levels are never visited.`, A.tree('tree', root, { hl }), A.text('Result', d, 'ok')); return; }
    A.step(`Level ${d}: ${q.map(n => n.val).join(', ')} all have children. Go one level deeper.`, A.tree('tree', root, { hl }));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
}
A.scenario('Shallow leaf', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Chain', '[2,null,3,null,4]', () => run([2, null, 3, null, 4]));
""",
        ),
    ],
)
