"""889. Construct Binary Tree from Preorder and Postorder Traversal"""

PROBLEM = dict(
    num=889,
    slug='construct-binary-tree-from-preorder-and-postorder-traversal',
    title='Construct Binary Tree from Preorder and Postorder Traversal',
    diff='Medium',
    topic='Divide & Conquer',
    spec=r"""
All values are different. Build a binary tree from its `preorder` and `postorder` traversal. If several trees are possible, any of them is accepted.

**Example**
```
[1,2,4,5,3,6,7], [4,5,2,6,7,3,1] → [1,2,3,4,5,6,7]
```

**Constraints**
* `1 <= n <= 30`
""",
    test=r"""
static TreeFromPrePost solution;

static void orders(TreeNode* n, std::vector<int>& pre, std::vector<int>& post) {
    if (n == nullptr) return;
    pre.push_back(n->val);
    orders(n->left, pre, post);
    orders(n->right, pre, post);
    post.push_back(n->val);
}

static void check(const std::vector<int>& pre, const std::vector<int>& post) {
    std::vector<int> a;
    std::vector<int> b;
    orders(solution.constructFromPrePost(pre, post), a, b);
    expectEqual(pre, a);
    expectEqual(post, b);
}

TEST(examples) {
    check({1, 2, 4, 5, 3, 6, 7}, {4, 5, 2, 6, 7, 3, 1});
    check({1}, {1});
    check({2, 1, 3}, {3, 1, 2});
    check({1, 2, 3, 4, 5}, {3, 4, 2, 5, 1});
}
""",
    versions=[
        dict(
            name='Search each time',
            idea='Find the left child in the postorder with a loop.',
            approach=r"""
**Copies of the ranges.** The same rule with copied ranges and a linear search. This is easier to read, but each level copies its values.

* Time: **O(n²)** — search and copies in every call, if the tree is a chain.
* Space: **O(n²)** — the copied arrays of all open calls, if the tree is a chain.
""",
            code=r"""
class TreeFromPrePost {
public:
    TreeNode* constructFromPrePost(const std::vector<int>& preorder, const std::vector<int>& postorder) {
        int n = std::ssize(preorder);
        if (n == 0) return nullptr;
        TreeNode* root = new TreeNode(preorder[0]);
        if (n == 1) return root;
        int left = 1;
        while (postorder[left - 1] != preorder[1]) ++left;
        root->left = constructFromPrePost(std::vector<int>(preorder.begin() + 1, preorder.begin() + left + 1),
                                          std::vector<int>(postorder.begin(), postorder.begin() + left));
        root->right = constructFromPrePost(std::vector<int>(preorder.begin() + left + 1, preorder.begin() + n),
                                           std::vector<int>(postorder.begin() + left, postorder.begin() + n - 1));
        return root;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, Q) {
  let T = null; A.step('Cut both arrays into parts.', A.arr('preorder', P), A.arr('postorder', Q)); const f = (a, b, p, k) => { if (!a.length) return; const x = A.node(a[0]); if (p) p[k] = x; else T = x; const l = a.length > 1 ? b.indexOf(a[1]) + 1 : 0; A.step(a.length > 1 ? `Root ${a[0]}. Search ${a[1]}: found after ${l} step${l > 1 ? 's' : ''}.` : `${a[0]} is a leaf.`, A.arr('preorder part', a, { hl: { 0: 'cur', [a.length > 1 ? 1 : -1]: 'ok' } }), A.arr('postorder part', b, { hl: Object.fromEntries([...Array(l).keys()].map(i => [i, i === l - 1 ? 'ok' : 'sel'])) }), A.tree('tree', T, { hl: { [x.id]: 'cur' } })); f(a.slice(1, l + 1), b.slice(0, l), x, 'left'); f(a.slice(l + 1), b.slice(l, -1), x, 'right'); }; f(P, Q, null); A.step('All nodes are placed.', A.tree('Result', T));
}
A.scenario('Complete tree', '7 nodes', () => run([1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1]));
""",
        ),
        dict(
            name='Map of positions',
            idea='The value after the root in the preorder is the root of the left subtree; its place in the postorder gives the size.',
            approach=r"""
**Sizes from the postorder.** The first value of a range is the root. The next one is the root of the left subtree. In the postorder, the left subtree ends exactly at this value, which gives its size. If a node has only one child, both sides are possible; here it always becomes the left one. A table stores the position of each value.

* Time: **O(n)** — constant work per node.
* Space: **O(n)** — the table and the recursion.
""",
            code=r"""
class TreeFromPrePost {
    std::vector<int> preorder;
    std::vector<int> place;

public:
    TreeNode* constructFromPrePost(const std::vector<int>& preorder, const std::vector<int>& postorder) {
        this->preorder = preorder;
        place = std::vector<int>(preorder.size() + 1);
        for (int i = 0; i < std::ssize(postorder); ++i) place[postorder[i]] = i;
        return build(0, 0, static_cast<int>(preorder.size()));
    }

private:
    TreeNode* build(int pre, int post, int size) {
        if (size == 0) return nullptr;
        TreeNode* root = new TreeNode(preorder[pre]);
        if (size == 1) return root;
        int left = place[preorder[pre + 1]] - post + 1;
        root->left = build(pre + 1, post, left);
        root->right = build(pre + 1 + left, post + left, size - 1 - left);
        return root;
    }
};
""",
            trace=r"""
function run(P, Q) {
  let T = null; const n = P.length; A.step('Preorder begins with the root, postorder ends with it.', A.arr('preorder', P), A.arr('postorder', Q)); const f = (a, b, s, p, k) => { if (!s) return; const x = A.node(P[a]); if (p) p[k] = x; else T = x; const l = s > 1 ? Q.indexOf(P[a + 1]) - b + 1 : 0; A.step(s > 1 ? `${P[a]} is the root of ${s} nodes. The left child is ${P[a + 1]}, its subtree has ${l} node${l > 1 ? 's' : ''}.` : `${P[a]} is a leaf.`, A.arr('preorder', P, { range: [a, a + s - 1], hl: { [a]: 'cur', [s > 1 ? a + 1 : -1]: 'ok' } }), A.arr('postorder', Q, { range: [b, b + s - 1], hl: { [s > 1 ? b + l - 1 : -1]: 'ok' } }), A.tree('tree', T, { hl: { [x.id]: 'cur' } })); f(a + 1, b, l, x, 'left'); f(a + 1 + l, b + l, s - 1 - l, x, 'right'); }; f(0, 0, n, null); A.step('All nodes are placed.', A.tree('Result', T));
}
A.scenario('Complete tree', '7 nodes', () => run([1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1]));
A.scenario('A node with one child', '4 nodes', () => run([1, 2, 3, 4], [3, 2, 4, 1]));
""",
        ),
    ],
)
