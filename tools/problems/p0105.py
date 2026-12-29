"""105. Construct Binary Tree from Preorder and Inorder Traversal"""

PROBLEM = dict(
    num=105,
    slug='construct-binary-tree-from-preorder-and-inorder-traversal',
    title='Construct Binary Tree from Preorder and Inorder Traversal',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Given the `preorder` and `inorder` traversals of a binary tree with **unique** values, build and return the tree.

**Example 1**
```
Input:  preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

**Example 2**
```
Input:  preorder = [-1], inorder = [-1]
Output: [-1]
```

**Constraints**
* `1 <= n <= 3000`; values are unique.
""",
    test=r"""
static BuildTreePreIn solution;

TEST(example1) {
    expectEqual({3, 9, 20, std::nullopt, std::nullopt, 15, 7},
                TreeNode::toList(solution.buildTree({3, 9, 20, 15, 7}, {9, 3, 15, 20, 7})));
}

TEST(single) { expectEqual({-1}, TreeNode::toList(solution.buildTree({-1}, {-1}))); }

TEST(leftChain) { expectEqual({3, 2, std::nullopt, 1}, TreeNode::toList(solution.buildTree({3, 2, 1}, {1, 2, 3}))); }
""",
    versions=[
        dict(
            name='Linear search for the root',
            idea='Same divide-and-conquer, but scan the inorder range to find each root.',
            approach=r"""
**No map.** Find the root's inorder position by scanning `inorder[lo..hi]`.

* Time: **O(n²)** — a skewed tree makes each scan linear.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class BuildTreePreIn {
    int next = 0;

public:
    TreeNode* buildTree(const std::vector<int>& preorder, const std::vector<int>& inorder) {
        next = 0;
        return build(preorder, inorder, 0, static_cast<int>(inorder.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& preorder, const std::vector<int>& inorder, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(preorder[next++]);
        int m = lo;
        while (inorder[m] != root->val) ++m;
        root->left = build(preorder, inorder, lo, m - 1);
        root->right = build(preorder, inorder, m + 1, hi);
        return root;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(pre, ino) {
  let next = 0, root = null, scans = 0;
  function build(lo, hi, attach) {
    if (lo > hi) return;
    const v = pre[next++], n = A.node(v); if (!root) root = n; attach(n);
    let m = lo; while (ino[m] !== v) { m++; scans++; }
    scans++;
    A.step(`Root ${v}: scan inorder ${lo}..${hi} to find it at ${m}.`, A.arr('inorder', ino, { range: [lo, hi], hl: { [m]: 'cur' } }), A.tree('tree', root, { hl: { [n.id]: 'cur' } }), A.vars({ comparisons: scans }));
    build(lo, m - 1, c => (n.left = c)); build(m + 1, hi, c => (n.right = c));
  }
  build(0, ino.length - 1, () => {});
  A.step(`Done after ${scans} comparisons. A skewed tree needs about n²/2.`, A.tree('tree', root));
}
A.scenario('Skewed tree', 'preorder = [1,2,3,4], inorder = [4,3,2,1]', () => run([1, 2, 3, 4], [4, 3, 2, 1]));
""",
        ),
        dict(
            name='Hash map of inorder positions',
            idea="Preorder's first value is the root; its position in inorder splits the left and right subtrees.",
            approach=r"""
**Divide by the root.** The next unused preorder value is the root of the current inorder range `[lo, hi]`. Its inorder index `m`
splits the range: `[lo, m-1]` is the left subtree, `[m+1, hi]` the right. Build left first, because preorder lists the left subtree
before the right. A `MyHashMap` from value to inorder index makes each split O(1).

* Time: **O(n)** — one map lookup per node.
* Space: **O(n)** — the map and the recursion stack.
""",
            code=r"""
class BuildTreePreIn {
    int next = 0;
    MyHashMap<int, int> inorderIndex;

public:
    TreeNode* buildTree(const std::vector<int>& preorder, const std::vector<int>& inorder) {
        inorderIndex = {};
        for (int i = 0; i < std::ssize(inorder); ++i) inorderIndex[inorder[i]] = i;
        next = 0;
        return build(preorder, 0, static_cast<int>(inorder.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& preorder, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(preorder[next++]);
        int m = inorderIndex.at(root->val);
        root->left = build(preorder, lo, m - 1);
        root->right = build(preorder, m + 1, hi);
        return root;
    }
};
""",
            trace=r"""
function run(pre, ino) {
  let next = 0; const idx = new Map(ino.map((v, i) => [v, i]));
  let root = null;
  A.step('Map each value to its inorder position. Preorder gives the roots in order; inorder tells what is left and right of each root.', A.arr('preorder', pre), A.arr('inorder', ino), A.hashTable('value → inorder index', idx));
  function build(lo, hi, attach) {
    if (lo > hi) return null;
    const v = pre[next], n = A.node(v), m = idx.get(v);
    if (!root) root = n; attach(n);
    A.step(`preorder[${next}] = ${v} is the root of inorder range ${lo}..${hi}. It sits at inorder index ${m}: left subtree ${lo}..${m - 1}, right subtree ${m + 1}..${hi}.`, A.arr('preorder', pre, { hl: { [next]: 'cur' } }), A.arr('inorder', ino, { range: [lo, hi], hl: { [m]: 'cur' } }), A.tree('tree being built', root, { hl: { [n.id]: 'cur' } }));
    next++;
    build(lo, m - 1, c => (n.left = c));
    build(m + 1, hi, c => (n.right = c));
    return n;
  }
  build(0, ino.length - 1, () => {});
  A.step('Every value has been placed.', A.tree('tree', root), A.text('Result', 'tree built', 'ok'));
}
A.scenario('Classic', 'preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]', () => run([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]));
""",
        ),
    ],
)
