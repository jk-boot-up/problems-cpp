"""814. Binary Tree Pruning"""

PROBLEM = dict(
    num=814,
    slug='binary-tree-pruning',
    title='Binary Tree Pruning',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Remove every subtree that contains no 1 and return the root (or `null`).

**Example**
```
[1,null,0,0,1]      → [1,null,0,null,1]
[1,0,1,0,0,0,1]     → [1,null,1,null,1]
[1,1,0,1,1,0,1,0]   → [1,1,0,1,1,null,1]
```

**Constraints**
* up to `200` nodes with values 0 and 1
""",
    test=r"""
static PruneTree solution;

TEST(examples) {
    expectEqual(TreeNode::toList(TreeNode::of({1, null, 0, null, 1})),
                TreeNode::toList(solution.pruneTree(TreeNode::of({1, null, 0, 0, 1}))));
    expectEqual(TreeNode::toList(TreeNode::of({1, null, 1, null, 1})),
                TreeNode::toList(solution.pruneTree(TreeNode::of({1, 0, 1, 0, 0, 0, 1}))));
    expectEqual(TreeNode::toList(TreeNode::of({1, 1, 0, 1, 1, null, 1})),
                TreeNode::toList(solution.pruneTree(TreeNode::of({1, 1, 0, 1, 1, 0, 1, 0}))));
    expectTrue(solution.pruneTree(TreeNode::of({0, 0, 0})) == nullptr);
}
""",
    versions=[
        dict(
            name='Search for a 1 at each node',
            idea='Ask for every node from the top whether its subtree contains a 1.',
            approach=r"""
**Top down.** If the subtree has no 1, cut it off at once; otherwise go on with the children. The lower nodes are searched again for each node above.

* Time: **O(n · h)** — O(n²) for a chain.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class PruneTree {
public:
    TreeNode* pruneTree(TreeNode* root) {
        if (!containsOne(root)) return nullptr;
        root->left = pruneTree(root->left);
        root->right = pruneTree(root->right);
        return root;
    }

private:
    bool containsOne(TreeNode* node) {
        return node != nullptr && (node->val == 1 || containsOne(node->left) || containsOne(node->right));
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const R = A.mkTree(a), L = n => (n ? [n, ...L(n.left), ...L(n.right)] : []); A.step('Ask from the top: is there a 1 below?', A.tree('tree', R)); const f = n => { if (!n) return null; const S = L(n), o = S.some(x => x.val); A.step(o ? 'This subtree contains a 1.' : 'No 1 here: cut the whole subtree off.', A.tree('tree', R, { hl: { ...Object.fromEntries(S.map(x => [x.id, o ? 'sel' : 'bad'])), ...(o ? { [n.id]: 'cur' } : {}) } })); if (!o) return null; n.left = f(n.left); n.right = f(n.right); return n; }; const r = f(R); A.step('Pruned.', r ? A.tree('Result', r) : A.text('Result', 'null', 'bad'));
}
A.scenario('Two subtrees vanish', '[1,0,1,0,0,0,1]', () => run([1, 0, 1, 0, 0, 0, 1]));
""",
        ),
        dict(
            name='Prune from below',
            idea='After both children are pruned, a node can go if it is a leaf with 0.',
            approach=r"""
**Post-order.** A pruned child is either `nullptr` or contains a 1. So the subtree of a node contains a 1 exactly if the node has the value 1 or still has a child.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
""",
            code=r"""
class PruneTree {
public:
    TreeNode* pruneTree(TreeNode* root) {
        if (root == nullptr) return nullptr;
        root->left = pruneTree(root->left);
        root->right = pruneTree(root->right);
        return root->val == 0 && root->left == nullptr && root->right == nullptr ? nullptr : root;
    }
};
""",
            trace=r"""
function run(a) {
  const R = A.mkTree(a); A.step('Begin with the leaves.', A.tree('tree', R)); let T = R; const f = n => { if (!n) return null; n.left = f(n.left); n.right = f(n.right); const x = !n.val && !n.left && !n.right; A.step(x ? 'This 0 has no children left: remove it.' : n.val ? 'A 1 stays.' : 'This 0 stays, because a 1 is below it.', A.tree('tree', T, { hl: { [n.id]: x ? 'bad' : 'ok' } })); return x ? null : n; }; T = R; const r = f(R); A.step(r ? 'Pruned.' : 'Nothing is left.', r ? A.tree('Result', r) : A.text('Result', 'null', 'bad'));
}
A.scenario('Two subtrees vanish', '[1,0,1,0,0,0,1]', () => run([1, 0, 1, 0, 0, 0, 1]));
A.scenario('A zero stays', '[1,null,0,0,1]', () => run([1, null, 0, 0, 1]));
""",
        ),
    ],
)
