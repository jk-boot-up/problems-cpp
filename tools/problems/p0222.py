"""222. Count Complete Tree Nodes"""

PROBLEM = dict(
    num=222,
    slug='count-complete-tree-nodes',
    title='Count Complete Tree Nodes',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Count the nodes of a **complete** binary tree: every level is full except possibly the last, which is filled from the left.

**Example 1**
```
Input:  [1,2,3,4,5,6]
Output: 6
```

**Example 2**
```
Input:  []
Output: 0
```

**Constraints**
* `0 <= n <= 5 * 10^4`; the tree is complete.

**Follow-up:** faster than O(n).
""",
    test=r"""
static CountCompleteTreeNodes solution;

TEST(lastLevelPartial) { expectEqual(6, solution.countNodes(TreeNode::of({1, 2, 3, 4, 5, 6}))); }

TEST(perfect) { expectEqual(7, solution.countNodes(TreeNode::of({1, 2, 3, 4, 5, 6, 7}))); }

TEST(empty) { expectEqual(0, solution.countNodes(nullptr)); }
""",
    versions=[
        dict(
            name='Count every node',
            idea='Ignore completeness and count all nodes recursively.',
            approach=r"""
**Plain traversal.** `count(n) = n == null ? 0 : 1 + count(left) + count(right)`.

* Time: **O(n)** — every node is visited.
* Space: **O(log n)** — the recursion depth of a complete tree.
""",
            code=r"""
class CountCompleteTreeNodes {
public:
    int countNodes(TreeNode* root) {
        return root == nullptr ? 0 : 1 + countNodes(root->left) + countNodes(root->right);
    }
};
""",
            tc='n',
            sc='log',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let c = 0;
  (function walk(n) { if (!n) return; c++; hl[n.id] = 'ok'; A.step(`Visit ${n.val}: ${c} so far.`, A.tree('tree', root, { hl })); walk(n.left); walk(n.right); })(root);
  A.step(`${c} nodes, after visiting every one of them.`, A.text('Result', c, 'ok'));
}
A.scenario('Partial last level', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6]));
""",
        ),
        dict(
            name='Perfect-subtree shortcut',
            idea='If the leftmost and rightmost depths match, the subtree is perfect (2^h − 1 nodes); otherwise recurse.',
            approach=r"""
**Compare edge heights.** Walk down the left edge and the right edge. If both heights are `h`, the subtree is perfect and has
`2^h - 1` nodes. Otherwise count `1 + count(left) + count(right)`; one of the two halves is always perfect, so only one branch goes deep.

* Time: **O(log² n)** — O(log n) levels of recursion, each measuring heights in O(log n).
* Space: **O(log n)** — the recursion depth.
""",
            code=r"""
class CountCompleteTreeNodes {
public:
    int countNodes(TreeNode* root) {
        if (root == nullptr) return 0;
        int left = 0, right = 0;
        for (TreeNode* n = root; n != nullptr; n = n->left) ++left;
        for (TreeNode* n = root; n != nullptr; n = n->right) ++right;
        if (left == right) return (1 << left) - 1;
        return 1 + countNodes(root->left) + countNodes(root->right);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {};
  A.step('In a complete tree, if the left edge and the right edge have the same height, that subtree is perfect.', A.tree('tree', root));
  function count(n) {
    if (!n) return 0;
    let l = 0, r = 0; for (let x = n; x; x = x.left) l++; for (let x = n; x; x = x.right) r++;
    if (l === r) {
      const mark = x => { if (!x) return; hl[x.id] = 'ok'; mark(x.left); mark(x.right); }; mark(n);
      A.step(`Subtree at ${n.val}: left and right heights are both ${l}, so it is perfect with 2^${l} − 1 = ${(1 << l) - 1} nodes. No need to visit them.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }));
      return (1 << l) - 1;
    }
    hl[n.id] = 'sel';
    A.step(`Subtree at ${n.val}: left height ${l}, right height ${r}. Not perfect, so count 1 plus both children.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }));
    return 1 + count(n.left) + count(n.right);
  }
  const c = count(root);
  A.step(`Total: ${c} nodes.`, A.tree('tree', root, { hl }), A.text('Result', c, 'ok'));
}
A.scenario('Partial last level', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Larger tree', '[1..12]', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]));
""",
        ),
    ],
)
