"""669. Trim a Binary Search Tree"""

PROBLEM = dict(
    num=669,
    slug='trim-a-binary-search-tree',
    title='Trim a Binary Search Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Remove every node whose value lies outside `[low, high]` from a BST, keeping the relative structure of the remaining nodes. Return the new root.

**Example**
```
root = [1,0,2], low = 1, high = 2           → [1,null,2]
root = [3,0,4,null,2,null,null,1], low = 1, high = 3 → [3,2,null,1]
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static TrimBST solution;

TEST(examples) {
    expectEqual({1, std::nullopt, 2}, TreeNode::toList(solution.trimBST(TreeNode::of({1, 0, 2}), 1, 2)));
    expectEqual({3, 2, std::nullopt, 1},
                TreeNode::toList(solution.trimBST(TreeNode::of({3, 0, 4, null, 2, null, null, 1}), 1, 3)));
}
""",
    versions=[
        dict(
            name='Recursive trimming',
            idea='A node below low can only keep its right subtree; above high, only its left subtree.',
            approach=r"""
**Recursion.** If `node->val < low`, its whole left subtree is too small: return `trim(node->right)`. If `node->val > high`, return
`trim(node->left)`. Otherwise trim both children and keep the node.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class TrimBST {
public:
    TreeNode* trimBST(TreeNode* root, int low, int high) {
        if (root == nullptr) return nullptr;
        if (root->val < low) return trimBST(root->right, low, high);
        if (root->val > high) return trimBST(root->left, low, high);
        root->left = trimBST(root->left, low, high);
        root->right = trimBST(root->right, low, high);
        return root;
    }
};
""",
            trace=r"""
function run(arr, lo, hi) {
  let root = A.mkTree(arr); const orig = A.mkTree(arr), hl = {};
  const mark = (n, c) => { if (!n) return; hl[n.id] = c; mark(n.left, c); mark(n.right, c); };
  const trim = n => {
    if (!n) return null;
    if (n.val < lo) { hl[n.id] = 'bad'; mark(n.left, 'bad'); A.step(`${n.val} < ${lo}: drop it and its left subtree; continue in its right subtree.`, A.tree('original', orig, { hl })); return trim(n.right); }
    if (n.val > hi) { hl[n.id] = 'bad'; mark(n.right, 'bad'); A.step(`${n.val} > ${hi}: drop it and its right subtree; continue in its left subtree.`, A.tree('original', orig, { hl })); return trim(n.left); }
    hl[n.id] = 'ok'; A.step(`${n.val} is in [${lo}, ${hi}]: keep it.`, A.tree('original', orig, { hl }));
    n.left = trim(n.left); n.right = trim(n.right); return n;
  };
  root = trim(root);
  A.step('The trimmed tree.', A.tree('trimmed', root));
}
A.scenario('[1, 3]', 'root = [3,0,4,null,2,null,null,1]', () => run([3, 0, 4, null, 2, null, null, 1], 1, 3));
""",
        ),
        dict(
            name='Two walks without recursion',
            idea='Find the new root and cut off the wrong parts on both borders.',
            approach=r"""
**Iterative.** First, move the root until it lies in the range. Then walk along the lower border: a left child that is too small is replaced by its right child. The upper border works in the same way with the sides swapped. All other nodes lie between the borders and stay.

* Time: **O(h)** — two walks down; up to `n` for a chain.
* Space: **O(1)**
""",
            code=r"""
class TrimBST {
public:
    TreeNode* trimBST(TreeNode* root, int low, int high) {
        while (root != nullptr && (root->val < low || root->val > high))
            root = root->val < low ? root->right : root->left;
        for (TreeNode* node = root; node != nullptr; node = node->left)
            while (node->left != nullptr && node->left->val < low) node->left = node->left->right;
        for (TreeNode* node = root; node != nullptr; node = node->right)
            while (node->right != nullptr && node->right->val > high) node->right = node->right->left;
        return root;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(V, l, h) {
  let R = A.mkTree(V); A.step(`Keep the values from ${l} to ${h}.`, A.tree('tree', R)); while (R && (R.val < l || R.val > h)) { const s = R.val < l; A.step(`The root ${R.val} is too ${s ? 'small: go to the right' : 'large: go to the left'}.`, A.tree('tree', R, { hl: { [R.id]: 'bad' } })); R = s ? R.right : R.left; } if (!R) { A.step('Nothing is left.', A.text('Result', 'null', 'bad')); return; } A.step(`The root ${R.val} stays.`, A.tree('tree', R, { hl: { [R.id]: 'ok' } })); for (const [k, o, t, w] of [['left', 'right', v => v < l, 'small'], ['right', 'left', v => v > h, 'large']]) for (let x = R; x; x = x[k]) { while (x[k] && t(x[k].val)) { A.step(`${x[k].val} is too ${w}: replace it by its ${o} child.`, A.tree('tree', R, { hl: { [x.id]: 'cur', [x[k].id]: 'bad' } })); x[k] = x[k][o]; } A.step(x[k] ? `The ${k} child of ${x.val} fits.` : `${x.val} has no ${k} child any more: this border is finished.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } })); } A.step('Done.', A.tree('Result', R));
}
A.scenario('Keep 1 to 3', '[3,0,4,null,2,null,null,1]', () => run([3, 0, 4, null, 2, null, null, 1], 1, 3));
A.scenario('New root', '[2,1,5,null,null,4,7], 3 to 6', () => run([2, 1, 5, null, null, 4, 7], 3, 6));
""",
        ),
    ],
)
