"""235. Lowest Common Ancestor of a Binary Search Tree"""

PROBLEM = dict(
    num=235,
    slug='lowest-common-ancestor-of-a-binary-search-tree',
    title='Lowest Common Ancestor of a Binary Search Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Given a BST and two of its nodes `p` and `q`, return their lowest common ancestor (a node is a descendant of itself).

**Example**
```
root = [6,2,8,0,4,7,9,null,null,3,5]: p = 2, q = 8 → 6;  p = 2, q = 4 → 2
```

**Constraints**
* `2 <= n <= 10^5`; values are unique; `p` and `q` exist.
""",
    test=r"""
static LowestCommonAncestorBST solution;
static TreeNode* root = TreeNode::of({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});

static TreeNode* node(int v) {
    TreeNode* n = root;
    while (n->val != v) n = v < n->val ? n->left : n->right;
    return n;
}

TEST(examples) {
    expectEqual(6, solution.lowestCommonAncestor(root, node(2), node(8))->val);
    expectEqual(2, solution.lowestCommonAncestor(root, node(2), node(4))->val);
    expectEqual(4, solution.lowestCommonAncestor(root, node(3), node(5))->val);
}
""",
    versions=[
        dict(
            name='Compare both paths',
            idea='Collect the way to each node and find the last common entry.',
            approach=r"""
**Two lists.** The search path from the root to a node is unique. Both paths begin equally; the last node they share is the lowest common ancestor.

* Time: **O(h)** — two paths; O(n) for a chain.
* Space: **O(h)** — both paths.
""",
            code=r"""
class LowestCommonAncestorBST {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        std::vector<TreeNode*> a = path(root, p->val);
        std::vector<TreeNode*> b = path(root, q->val);
        int i = 0;
        while (i + 1 < std::min(static_cast<int>(a.size()), static_cast<int>(b.size())) && a[i + 1] == b[i + 1]) ++i;
        return a[i];
    }

private:
    std::vector<TreeNode*> path(TreeNode* node, int target) {
        std::vector<TreeNode*> path = {node};
        while (node->val != target) {
            node = target < node->val ? node->left : node->right;
            path.push_back(node);
        }
        return path;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V, p, q) {
  const R = A.mkTree(V), W = []; A.step('Search both nodes from the root.', A.tree('tree', R)); for (const t of [p, q]) { const P = []; let x = R; for (;;) { P.push(x); A.step(x.val === t ? `${t} found.` : `${t} is ${t < x.val ? 'smaller' : 'larger'} than ${x.val}: go ${t < x.val ? 'left' : 'right'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(k => [k.id, 'sel'])), [x.id]: x.val === t ? 'ok' : 'cur' } }), A.arr(`path to ${t}`, P.map(k => k.val), { noIdx: true })); if (x.val === t) break; x = t < x.val ? x.left : x.right; } W.push(P); } let i = 0; while (i + 1 < Math.min(W[0].length, W[1].length) && W[0][i + 1] === W[1][i + 1]) i++; const H = Object.fromEntries([...Array(i + 1).keys()].map(k => [k, 'ok'])); A.step('Compare the paths from the left.', A.arr(`path to ${p}`, W[0].map(k => k.val), { hl: H }), A.arr(`path to ${q}`, W[1].map(k => k.val), { hl: H })); A.step(`The last common node is ${W[0][i].val}.`, A.tree('tree', R, { hl: { [W[0][i].id]: 'ok' } }), A.text('Result', W[0][i].val, 'ok'));
}
A.scenario('Deep split', 'p = 3, q = 5', () => run([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 3, 5));
A.scenario('One node above the other', 'p = 2, q = 4', () => run([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 2, 4));
""",
        ),
        dict(
            name='Walk down by value',
            idea='In a BST, walk down from the root: go left if both values are smaller, right if both are larger; otherwise you are at the split.',
            approach=r"""
**Use the ordering.** If both values are below the current node, the LCA is in the left subtree; if both are above, in the right. Otherwise
the current node separates them (or equals one of them): it is the LCA.

* Time: **O(h)** — one root-to-node walk.
* Space: **O(1)** — iterative.
""",
            code=r"""
class LowestCommonAncestorBST {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        TreeNode* n = root;
        while (true) {
            if (p->val < n->val && q->val < n->val) n = n->left;
            else if (p->val > n->val && q->val > n->val) n = n->right;
            else return n;
        }
    }
};
""",
            trace=r"""
function run(arr, p, q) {
  const root = A.mkTree(arr), hl = {}; let n = root;
  const find = (x, v) => (!x ? null : x.val === v ? x : find(v < x.val ? x.left : x.right, v));
  hl[find(root, p).id] = hl[find(root, q).id] = 'alt';
  A.step(`Find the lowest common ancestor of ${p} and ${q} (purple). Start at the root and use the BST order to choose a direction.`, A.tree('BST', root, { hl }));
  while (true) {
    if (p < n.val && q < n.val) { A.step(`${p} and ${q} are both smaller than ${n.val}: go left.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } })); n = n.left; }
    else if (p > n.val && q > n.val) { A.step(`${p} and ${q} are both larger than ${n.val}: go right.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } })); n = n.right; }
    else { A.step(`${n.val} separates ${p} and ${q} (or is one of them): it is the LCA.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'ok' } }), A.text('Result', n.val, 'ok')); return; }
  }
}
A.scenario('Split deep', 'p = 3, q = 5', () => run([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 3, 5));
A.scenario('Split at the root', 'p = 2, q = 8', () => run([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 2, 8));
""",
        ),
    ],
)
