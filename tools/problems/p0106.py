"""106. Construct Binary Tree from Inorder and Postorder Traversal"""

PROBLEM = dict(
    num=106,
    slug='construct-binary-tree-from-inorder-and-postorder-traversal',
    title='Construct Binary Tree from Inorder and Postorder Traversal',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Given the `inorder` and `postorder` traversals of a binary tree with **unique** values, build and return the tree.

**Example 1**
```
Input:  inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
Output: [3,9,20,null,null,15,7]
```

**Example 2**
```
Input:  inorder = [-1], postorder = [-1]
Output: [-1]
```

**Constraints**
* `1 <= n <= 3000`; values are unique.
""",
    test=r"""
static BuildTreeInPost solution;

TEST(example1) {
    expectEqual({3, 9, 20, std::nullopt, std::nullopt, 15, 7},
                TreeNode::toList(solution.buildTree({9, 3, 15, 20, 7}, {9, 15, 7, 20, 3})));
}

TEST(single) { expectEqual({-1}, TreeNode::toList(solution.buildTree({-1}, {-1}))); }

TEST(rightChain) {
    expectEqual({1, std::nullopt, 2, std::nullopt, 3}, TreeNode::toList(solution.buildTree({1, 2, 3}, {3, 2, 1})));
}
""",
    versions=[
        dict(
            name='Cut the arrays',
            idea='Find the root in the inorder array and build both sides from copies.',
            approach=r"""
**Direct translation.** The last value in postorder is the root. In inorder, it separates the left from the right side. The size of the left side also tells where to cut the postorder array.

* Time: **O(n²)** — a search and copies for each node of a chain; O(n log n) for a balanced tree.
* Space: **O(n²)** — the copies on all levels of a chain.
""",
            code=r"""
class BuildTreeInPost {
public:
    TreeNode* buildTree(const std::vector<int>& inorder, const std::vector<int>& postorder) {
        int n = std::ssize(inorder);
        if (n == 0) return nullptr;
        TreeNode* root = new TreeNode(postorder[n - 1]);
        int i = 0;
        while (inorder[i] != root->val) ++i;
        root->left = buildTree(std::vector<int>(inorder.begin(), inorder.begin() + i),
                               std::vector<int>(postorder.begin(), postorder.begin() + i));
        root->right = buildTree(std::vector<int>(inorder.begin() + i + 1, inorder.begin() + n),
                                std::vector<int>(postorder.begin() + i, postorder.begin() + n - 1));
        return root;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(I, P) {
  const N = { r: null }; A.step('The last value in postorder is the root.', A.arr('inorder', I), A.arr('postorder', P)); const f = (a, b, set) => { const n = a.length; if (!n) return; const x = A.node(b[n - 1]), i = a.indexOf(b[n - 1]); set(x); A.step(`Root ${x.val}: ${i} value${i === 1 ? '' : 's'} on the left, ${n - 1 - i} on the right.`, A.arr('inorder', a, { hl: { ...Object.fromEntries(a.map((_, k) => [k, k < i ? 'sel' : 'alt'])), [i]: 'cur' } }), A.arr('postorder', b, { hl: { ...Object.fromEntries(b.map((_, k) => [k, k < i ? 'sel' : 'alt'])), [n - 1]: 'cur' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } })); f(a.slice(0, i), b.slice(0, i), y => (x.left = y)); f(a.slice(i + 1), b.slice(i, n - 1), y => (x.right = y)); }; f(I, P, x => (N.r = x)); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Five nodes', '[9,3,15,20,7] and [9,15,7,20,3]', () => run([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]));
A.scenario('Chain', '[1,2,3] and [3,2,1]', () => run([1, 2, 3], [3, 2, 1]));
""",
        ),
        dict(
            name='Hash map, walk postorder backwards',
            idea="Postorder's last value is the root; build the right subtree first while walking postorder backwards.",
            approach=r"""
**Mirror of the preorder version.** Read postorder from the end: each value is the root of the current inorder range. Split at its
inorder index (from a `MyHashMap`), and build the **right** subtree before the left, because postorder read backwards visits
root, right, left.

* Time: **O(n)** — one map lookup per node.
* Space: **O(n)** — the map and the recursion stack.
""",
            code=r"""
class BuildTreeInPost {
    int next = 0;
    MyHashMap<int, int> inorderIndex;

public:
    TreeNode* buildTree(const std::vector<int>& inorder, const std::vector<int>& postorder) {
        inorderIndex = {};
        for (int i = 0; i < std::ssize(inorder); ++i) inorderIndex[inorder[i]] = i;
        next = std::ssize(postorder) - 1;
        return build(postorder, 0, static_cast<int>(inorder.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& postorder, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(postorder[next--]);
        int m = inorderIndex.at(root->val);
        root->right = build(postorder, m + 1, hi);
        root->left = build(postorder, lo, m - 1);
        return root;
    }
};
""",
            trace=r"""
function run(ino, post) {
  let next = post.length - 1, root = null; const idx = new Map(ino.map((v, i) => [v, i]));
  A.step('Read postorder from the end: root, then the right subtree, then the left.', A.arr('inorder', ino), A.arr('postorder', post), A.hashTable('value → inorder index', idx));
  function build(lo, hi, attach) {
    if (lo > hi) return;
    const v = post[next], n = A.node(v), m = idx.get(v); if (!root) root = n; attach(n);
    A.step(`postorder[${next}] = ${v} is the root of inorder ${lo}..${hi}. Build its right part ${m + 1}..${hi} first, then its left part ${lo}..${m - 1}.`, A.arr('postorder', post, { hl: { [next]: 'cur' } }), A.arr('inorder', ino, { range: [lo, hi], hl: { [m]: 'cur' } }), A.tree('tree being built', root, { hl: { [n.id]: 'cur' } }));
    next--;
    build(m + 1, hi, c => (n.right = c)); build(lo, m - 1, c => (n.left = c));
  }
  build(0, ino.length - 1, () => {});
  A.step('The tree is complete.', A.tree('tree', root), A.text('Result', 'tree built', 'ok'));
}
A.scenario('Classic', 'inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]', () => run([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]));
""",
        ),
    ],
)
