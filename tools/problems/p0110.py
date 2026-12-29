"""110. Balanced Binary Tree"""

PROBLEM = dict(
    num=110,
    slug='balanced-binary-tree',
    title='Balanced Binary Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return `true` if a binary tree is **height-balanced**: for every node, the heights of its two subtrees differ by at most 1.

**Example**
```
[3,9,20,null,null,15,7]     → true
[1,2,2,3,3,null,null,4,4]   → false
```

**Constraints**
* `0 <= n <= 5000`
""",
    test=r"""
static BalancedBinaryTree solution;

TEST(examples) {
    expectTrue(solution.isBalanced(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectFalse(solution.isBalanced(TreeNode::of({1, 2, 2, 3, 3, null, null, 4, 4})));
    expectTrue(solution.isBalanced(nullptr));
}
""",
    versions=[
        dict(
            name='Measure heights at each node',
            idea='Compare the heights of both sides, then do the same for the children.',
            approach=r"""
**From the top.** For every node, both heights are measured completely, although the deeper nodes will be measured again later.

* Time: **O(n log n)** — in a balanced tree, each node is visited once per ancestor; an unbalanced node ends the check, so the worst case O(n · h) is rarely reached.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class BalancedBinaryTree {
public:
    bool isBalanced(TreeNode* root) {
        if (root == nullptr) return true;
        if (std::abs(height(root->left) - height(root->right)) > 1) return false;
        return isBalanced(root->left) && isBalanced(root->right);
    }

private:
    int height(TreeNode* node) { return node == nullptr ? 0 : 1 + std::max(height(node->left), height(node->right)); }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let w = 0; const h = x => { if (!x) return 0; w++; return 1 + Math.max(h(x.left), h(x.right)); }, D = {}; const I = x => (x ? [x.id, ...I(x.left), ...I(x.right)] : []); A.step('Begin at the root.', A.tree('tree', R)); const f = x => { if (!x) return true; const l = h(x.left), r = h(x.right), o = Math.abs(l - r) <= 1; A.step(`Node ${x.val}: heights ${l} and ${r}${o ? '' : ', the difference is too large'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries([...I(x.left), ...I(x.right)].map(i => [i, 'sel'])), [x.id]: o ? 'ok' : 'bad' } }), A.vars({ 'nodes visited': w })); return o && f(x.left) && f(x.right); }; const r = f(R); A.step(r ? 'All nodes are balanced.' : 'Not balanced.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Balanced', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Not balanced below the root', '[1,2,3,4,null,null,5,6,null,null,7]', () => run([1, 2, 3, 4, null, null, 5, 6, null, null, 7]));
""",
        ),
        dict(
            name='Height with early exit',
            idea="Compute heights bottom-up and return −1 as soon as any node's subtrees differ by more than one.",
            approach=r"""
**Post-order heights.** `height(n)` returns -1 if the subtree is unbalanced, otherwise its height. Each node checks both child heights
once, so the whole tree is checked in one pass.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class BalancedBinaryTree {
public:
    bool isBalanced(TreeNode* root) { return height(root) >= 0; }

private:
    int height(TreeNode* n) {
        if (n == nullptr) return 0;
        int l = height(n->left);
        if (l < 0) return -1;
        int r = height(n->right);
        if (r < 0 || std::abs(l - r) > 1) return -1;
        return 1 + std::max(l, r);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {};
  const h = n => {
    if (!n) return 0;
    const l = h(n.left); if (l < 0) return -1;
    const r = h(n.right);
    if (r < 0) return -1;
    if (Math.abs(l - r) > 1) { hl[n.id] = 'bad'; A.step(`${n.val}: left height ${l}, right height ${r}. They differ by more than 1, so the tree is not balanced.`, A.tree('tree', root, { hl })); return -1; }
    hl[n.id] = 'ok';
    A.step(`${n.val}: left ${l}, right ${r}: balanced here, height ${1 + Math.max(l, r)}.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }));
    return 1 + Math.max(l, r);
  };
  const ok = h(root) >= 0;
  A.step(ok ? 'Every node is balanced.' : 'Unbalanced.', A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Balanced', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Unbalanced', '[1,2,2,3,3,null,null,4,4]', () => run([1, 2, 2, 3, 3, null, null, 4, 4]));
""",
        ),
    ],
)
