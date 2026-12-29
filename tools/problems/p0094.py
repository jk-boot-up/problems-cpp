"""94. Binary Tree Inorder Traversal"""

PROBLEM = dict(
    num=94,
    slug='binary-tree-inorder-traversal',
    title='Binary Tree Inorder Traversal',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return the **inorder** traversal (left, node, right) of a binary tree's values.

**Example**
```
[1,null,2,3] → [1,3,2]
```

**Constraints**
* `0 <= n <= 100`

**Follow-up:** iteratively.
""",
    test=r"""
static InorderTraversal solution;

TEST(examples) {
    expectEqual({1, 3, 2}, solution.inorderTraversal(TreeNode::of({1, null, 2, 3})));
    expectEqual({4, 2, 5, 1, 3}, solution.inorderTraversal(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual({}, solution.inorderTraversal(nullptr));
}
""",
    versions=[
        dict(
            name='Recursive',
            idea='inorder(left), visit, inorder(right).',
            approach=r"""
**Recursion.** The call stack plays the role of the explicit stack.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — the recursion depth.
""",
            code=r"""
class InorderTraversal {
public:
    std::vector<int> inorderTraversal(TreeNode* root) {
        std::vector<int> out;
        walk(root, out);
        return out;
    }

private:
    void walk(TreeNode* n, std::vector<int>& out) {
        if (n == nullptr) return;
        walk(n->left, out);
        out.push_back(n->val);
        walk(n->right, out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], done = {};
  (function walk(n) { if (!n) return; walk(n.left); out.push(n.val); done[n.id] = 'ok'; A.step(`Left of ${n.val} done: visit ${n.val}.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }), A.arr('inorder', out)); walk(n.right); })(root);
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Iterative with a stack',
            idea='Left subtree, node, right subtree; iteratively, a stack holds the path of nodes still waiting to be visited.',
            approach=r"""
**Stack.** Push the left spine; pop a node, record it, move to its right child, and repeat.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(h)** — the stack.
""",
            code=r"""
class InorderTraversal {
public:
    std::vector<int> inorderTraversal(TreeNode* root) {
        std::vector<int> out;
        std::stack<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur != nullptr || !stack.empty()) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            out.push_back(cur->val);
            cur = cur->right;
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), st = [], out = [], done = {}; let cur = root;
  while (cur || st.length) {
    while (cur) { st.push(cur); cur = cur.left; }
    cur = st.pop(); out.push(cur.val); done[cur.id] = 'ok';
    A.step(`Pop ${cur.val}: its left side is finished, so visit it. Then go to its right child.`, A.tree('tree', root, { hl: { ...done, ...Object.fromEntries(st.map(n => [n.id, 'sel'])), [cur.id]: 'cur' } }), A.stack('stack', st.map(n => n.val)), A.arr('inorder', out));
    cur = cur.right;
  }
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
