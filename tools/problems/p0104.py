"""104. Maximum Depth of Binary Tree"""

PROBLEM = dict(
    num=104,
    slug='maximum-depth-of-binary-tree',
    title='Maximum Depth of Binary Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return the **maximum depth** of a binary tree: the number of nodes on the longest path from the root down to a leaf.

**Example 1**
```
Input:  root = [3,9,20,null,null,15,7]
Output: 3
```

**Example 2**
```
Input:  root = [1,null,2]
Output: 2
```

**Constraints**
* `0 <= n <= 10^4`; `-100 <= Node.val <= 100`
""",
    test=r"""
static MaximumDepth solution;

TEST(balanced) { expectEqual(3, solution.maxDepth(TreeNode::of({3, 9, 20, null, null, 15, 7}))); }

TEST(rightOnly) { expectEqual(2, solution.maxDepth(TreeNode::of({1, null, 2}))); }

TEST(empty) { expectEqual(0, solution.maxDepth(nullptr)); }
""",
    versions=[
        dict(
            name='Level-order BFS',
            idea='Count how many levels a breadth-first traversal visits.',
            approach=r"""
**Queue by levels.** Push the root; for each level, pop exactly the nodes currently in the queue and push their children. Count the levels.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — w is the widest level (up to about n/2).
""",
            code=r"""
class MaximumDepth {
public:
    int maxDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        std::queue<TreeNode*> queue;
        queue.push(root);
        int depth = 0;
        while (!queue.empty()) {
            ++depth;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return depth;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr); let q = [root], depth = 0; const done = {};
  while (q.length) {
    depth++;
    q.forEach(n => (done[n.id] = 'cur'));
    A.step(`Level ${depth}: ${q.map(n => n.val).join(', ')}.`, A.tree('tree', root, { hl: done }), A.arr('queue', q.map(n => n.val)), A.vars({ depth }));
    q.forEach(n => (done[n.id] = 'ok'));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
  A.step(`${depth} levels, so the depth is ${depth}.`, A.tree('tree', root, { hl: done }), A.text('Result', depth, 'ok'));
}
A.scenario('Balanced', 'root = [3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
""",
        ),
        dict(
            name='Recursive DFS',
            idea='The depth of a tree is one more than the deeper of its two subtrees.',
            approach=r"""
**Recursion.** `depth(null) = 0`; otherwise `1 + max(depth(left), depth(right))`.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — the recursion stack, where h is the tree height (O(n) when skewed).
""",
            code=r"""
class MaximumDepth {
public:
    int maxDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        return 1 + std::max(maxDepth(root->left), maxDepth(root->right));
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), done = {};
  A.step('The depth of a tree is 1 plus the deeper of its two subtrees. An empty tree has depth 0.', A.tree('tree', root));
  function depth(n) {
    if (!n) return 0;
    A.step(`Visit ${n.val}: first find the depths of its subtrees.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }));
    const l = depth(n.left), r = depth(n.right), d = 1 + Math.max(l, r);
    done[n.id] = 'ok';
    A.step(`${n.val}: left depth ${l}, right depth ${r}, so its depth is 1 + ${Math.max(l, r)} = ${d}.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'sel' } }), A.vars({ node: n.val, depth: d }));
    return d;
  }
  const d = depth(root);
  A.step(`The maximum depth is ${d}.`, A.tree('tree', root, { hl: done }), A.text('Result', d, 'ok'));
}
A.scenario('Balanced', 'root = [3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Skewed', 'root = [1,null,2,null,3]', () => run([1, null, 2, null, 3]));
""",
        ),
    ],
)
