"""145. Binary Tree Postorder Traversal"""

PROBLEM = dict(
    num=145,
    slug='binary-tree-postorder-traversal',
    title='Binary Tree Postorder Traversal',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return the **postorder** traversal (left, right, node) of a binary tree's values.

**Example**
```
[1,null,2,3] → [3,2,1]
```

**Constraints**
* `0 <= n <= 100`
""",
    test=r"""
static PostorderTraversal solution;

TEST(examples) {
    expectEqual({3, 2, 1}, solution.postorderTraversal(TreeNode::of({1, null, 2, 3})));
    expectEqual({4, 5, 2, 3, 1}, solution.postorderTraversal(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual({}, solution.postorderTraversal(nullptr));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Write the left side, the right side and then the node.',
            approach=r"""
**Direct translation.** The definition of postorder is already the algorithm.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class PostorderTraversal {
public:
    std::vector<int> postorderTraversal(TreeNode* root) {
        std::vector<int> out;
        visit(root, out);
        return out;
    }

private:
    void visit(TreeNode* node, std::vector<int>& out) {
        if (node == nullptr) return;
        visit(node->left, out);
        visit(node->right, out);
        out.push_back(node->val);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), O = [], S = [], D = {}; const W = (m, h) => A.step(m, A.tree('tree', R, { hl: { ...D, ...h } }), A.stack('open calls', S), A.arr('output', O, { noIdx: true })); W('Call for the root.', {}); const f = x => { if (!x) return; S.push(x.val); if (x.left || x.right) W(`${x.val} waits for its children.`, { [x.id]: 'cur' }); f(x.left); f(x.right); O.push(x.val); D[x.id] = 'ok'; W(`Write ${x.val}.`, {}); S.pop(); }; f(R); A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
""",
        ),
        dict(
            name='Reversed modified preorder',
            idea='Postorder (left, right, node) is the reverse of a node, right, left traversal, which is easy with a stack.',
            approach=r"""
**Reverse trick.** Traverse node, right, left with a stack (push the left child before the right), adding each value to the **front**
of the output list. The result is left, right, node.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the stack (plus the output).
""",
            code=r"""
class PostorderTraversal {
public:
    std::vector<int> postorderTraversal(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            out.push_back(n->val);  // node, right, left: the reverse of postorder
            if (n->left != nullptr) stack.push(n->left);
            if (n->right != nullptr) stack.push(n->right);
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), st = [root], out = [], done = {};
  A.step('Walk node → right → left, putting each value at the front of the output. Reversed, that is left → right → node.', A.tree('tree', root));
  while (st.length) {
    const n = st.pop(); out.unshift(n.val); done[n.id] = 'ok';
    if (n.left) st.push(n.left); if (n.right) st.push(n.right);
    A.step(`Pop ${n.val} and put it at the front of the output.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }), A.stack('stack', st.map(x => x.val)), A.arr('postorder', out, { hl: { 0: 'ok' } }));
  }
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Remember the last written node',
            idea='Leave a node on the stack until its right side is finished.',
            approach=r"""
**True postorder.** Go to the left as far as possible. The node on top may be written if it has no right child or if this child was written last. The output is created in the final order, so it need not be reversed.

* Time: **O(n)** — every node is pushed and removed once.
* Space: **O(h)** — the way from the root, up to `n`.
""",
            code=r"""
class PostorderTraversal {
public:
    std::vector<int> postorderTraversal(TreeNode* root) {
        std::vector<int> out;
        std::stack<TreeNode*> stack;
        TreeNode* node = root;
        TreeNode* last = nullptr;
        while (node != nullptr || !stack.empty()) {
            while (node != nullptr) {
                stack.push(node);
                node = node->left;
            }
            TreeNode* top = stack.top();
            if (top->right != nullptr && top->right != last) {
                node = top->right;
                continue;
            }
            last = stack.top();
            stack.pop();
            out.push_back(last->val);
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), S = [], O = [], D = {}; let x = R, l = null; const W = (m, h) => A.step(m, A.tree('tree', R, { hl: { ...D, ...h } }), A.stack('stack', S.map(y => y.val)), A.arr('output', O, { noIdx: true })); W('Begin at the root.', {}); while (x || S.length) { if (x) { const P = []; while (x) { S.push(x); P.push(x.val); x = x.left; } W(`Go to the left: push ${P.join(', ')}.`, { [S.at(-1).id]: 'cur' }); } const t = S.at(-1); if (t.right && t.right !== l) { W(`${t.val} still has a right side: go to ${t.right.val}.`, { [t.id]: 'sel', [t.right.id]: 'cur' }); x = t.right; continue; } l = S.pop(); O.push(l.val); D[l.id] = 'ok'; W(`Write ${l.val}.`, {}); } A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
""",
        ),
    ],
)
