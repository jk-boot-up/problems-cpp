"""144. Binary Tree Preorder Traversal"""

PROBLEM = dict(
    num=144,
    slug='binary-tree-preorder-traversal',
    title='Binary Tree Preorder Traversal',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return the **preorder** traversal (node, left, right) of a binary tree's values.

**Example**
```
[1,null,2,3] → [1,2,3]
```

**Constraints**
* `0 <= n <= 100`
""",
    test=r"""
static PreorderTraversal solution;

TEST(examples) {
    expectEqual({1, 2, 3}, solution.preorderTraversal(TreeNode::of({1, null, 2, 3})));
    expectEqual({1, 2, 4, 5, 3}, solution.preorderTraversal(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual({}, solution.preorderTraversal(nullptr));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Write the node, then the left and the right side.',
            approach=r"""
**Direct translation.** The definition of preorder is already the algorithm.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class PreorderTraversal {
public:
    std::vector<int> preorderTraversal(TreeNode* root) {
        std::vector<int> out;
        visit(root, out);
        return out;
    }

private:
    void visit(TreeNode* node, std::vector<int>& out) {
        if (node == nullptr) return;
        out.push_back(node->val);
        visit(node->left, out);
        visit(node->right, out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), O = [], S = [], H = {}; A.step('Call for the root.', A.tree('tree', R)); const f = x => { if (!x) return; S.push(x.val); O.push(x.val); A.step(`Write ${x.val}, then visit its children.`, A.tree('tree', R, { hl: { ...H, [x.id]: 'cur' } }), A.stack('open calls', S), A.arr('output', O, { noIdx: true })); H[x.id] = 'ok'; f(x.left); f(x.right); S.pop(); }; f(R); A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
""",
        ),
        dict(
            name='Iterative with a stack',
            idea='Visit a node, then its left subtree, then its right; with a stack, push the right child first so the left pops first.',
            approach=r"""
**Stack.** Pop a node, record it, push its right child then its left child.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the stack.
""",
            code=r"""
class PreorderTraversal {
public:
    std::vector<int> preorderTraversal(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            out.push_back(n->val);
            if (n->right != nullptr) stack.push(n->right);
            if (n->left != nullptr) stack.push(n->left);
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), st = [root], out = [], done = {};
  while (st.length) {
    const n = st.pop(); out.push(n.val); done[n.id] = 'ok';
    if (n.right) st.push(n.right); if (n.left) st.push(n.left);
    A.step(`Pop and visit ${n.val}. Push its right child, then its left child, so the left is visited first.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }), A.stack('stack', st.map(x => x.val)), A.arr('preorder', out));
  }
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Morris traversal',
            idea='Temporary links lead back from the left side to the right one.',
            approach=r"""
**Threads.** Before going to the left, the last node of the left side gets a link to the current node. When the link is followed, the left side is finished; it is removed and the way goes on to the right. Each node is written before going to the left.

* Time: **O(n)** — each edge is walked at most a constant number of times.
* Space: **O(1)** — besides the result; the tree is restored.
""",
            code=r"""
class PreorderTraversal {
public:
    std::vector<int> preorderTraversal(TreeNode* root) {
        std::vector<int> out;
        TreeNode* node = root;
        while (node != nullptr) {
            if (node->left == nullptr) {
                out.push_back(node->val);
                node = node->right;
                continue;
            }
            TreeNode* last = node->left;
            while (last->right != nullptr && last->right != node) last = last->right;
            if (last->right == nullptr) {
                out.push_back(node->val);
                last->right = node;
                node = node->left;
            } else {
                last->right = nullptr;
                node = node->right;
            }
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), O = [], T = new Map(); let x = R; const W = (h, m) => A.step(m, A.tree('tree', R, { hl: h }), A.arr('output', O, { noIdx: true }), A.arr('links', [...T].map(([a, b]) => `${a.val}→${b.val}`), { noIdx: true })); W({}, 'Begin at the root.'); const N = y => { if (T.has(y)) return T.get(y); return y.right; }; while (x) { if (!x.left) { O.push(x.val); const n = N(x); W({ [x.id]: 'ok' }, `${x.val} has no left child: write it${n ? ` and go to ${n.val}` : ''}.`); x = n; continue; } let l = x.left; while (l.right) l = l.right; if (!T.has(l)) { O.push(x.val); T.set(l, x); W({ [x.id]: 'ok', [l.id]: 'alt' }, `Write ${x.val}, link ${l.val} to it and go to the left.`); x = x.left; } else { T.delete(l); W({ [x.id]: 'cur', [l.id]: 'alt' }, `Back at ${x.val}: remove the link of ${l.val} and go to the right.`); x = N(x); } } A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
""",
        ),
    ],
)
