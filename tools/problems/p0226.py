"""226. Invert Binary Tree"""

PROBLEM = dict(
    num=226,
    slug='invert-binary-tree',
    title='Invert Binary Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Invert a binary tree (mirror it left-to-right) and return its root.

**Example 1**
```
Input:  [4,2,7,1,3,6,9]
Output: [4,7,2,9,6,3,1]
```

**Example 2**
```
Input:  [2,1,3]
Output: [2,3,1]
```

**Constraints**
* `0 <= n <= 100`; `-100 <= Node.val <= 100`
""",
    test=r"""
static InvertBinaryTree solution;

TEST(full) {
    expectEqual({4, 7, 2, 9, 6, 3, 1}, TreeNode::toList(solution.invertTree(TreeNode::of({4, 2, 7, 1, 3, 6, 9}))));
}

TEST(small) { expectEqual({2, 3, 1}, TreeNode::toList(solution.invertTree(TreeNode::of({2, 1, 3})))); }

TEST(empty) { expectTrue(solution.invertTree(nullptr) == nullptr); }
""",
    versions=[
        dict(
            name='Iterative BFS',
            idea="Visit nodes level by level with a queue and swap each node's children.",
            approach=r"""
**Queue.** Pop a node, swap its children, push the non-null children. No recursion.

* Time: **O(n)** — each node is processed once.
* Space: **O(w)** — the widest level sits in the queue.
""",
            code=r"""
class InvertBinaryTree {
public:
    TreeNode* invertTree(TreeNode* root) {
        if (root == nullptr) return nullptr;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            TreeNode* n = queue.front();
            queue.pop();
            TreeNode* t = n->left;
            n->left = n->right;
            n->right = t;
            if (n->left != nullptr) queue.push(n->left);
            if (n->right != nullptr) queue.push(n->right);
        }
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), q = [root], done = {};
  while (q.length) {
    const n = q.shift();
    [n.left, n.right] = [n.right, n.left];
    done[n.id] = 'ok';
    [n.left, n.right].forEach(c => c && q.push(c));
    A.step(`Pop ${n.val}, swap its children, and queue them.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }), A.arr('queue', q.map(x => x.val)));
  }
  A.step('The queue is empty. The tree is mirrored.', A.tree('tree', root, { hl: done }));
}
A.scenario('Full tree', 'root = [4,2,7,1,3,6,9]', () => run([4, 2, 7, 1, 3, 6, 9]));
""",
        ),
        dict(
            name='Recursive swap',
            idea="Swap every node's left and right children; the whole tree becomes its mirror image.",
            approach=r"""
**Recursion.** Invert both subtrees, then swap them.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class InvertBinaryTree {
public:
    TreeNode* invertTree(TreeNode* root) {
        if (root == nullptr) return nullptr;
        TreeNode* left = invertTree(root->left);
        root->left = invertTree(root->right);
        root->right = left;
        return root;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), done = {};
  A.step('Mirror the tree by swapping the two children of every node.', A.tree('tree', root));
  (function inv(n) {
    if (!n) return;
    inv(n.left); inv(n.right);
    [n.left, n.right] = [n.right, n.left];
    done[n.id] = 'ok';
    A.step(`Both subtrees of ${n.val} are already mirrored. Swap its left and right children.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }));
  })(root);
  A.step('Every node has been swapped. The tree is its own mirror image.', A.tree('tree', root, { hl: done }));
}
A.scenario('Full tree', 'root = [4,2,7,1,3,6,9]', () => run([4, 2, 7, 1, 3, 6, 9]));
""",
        ),
    ],
)
