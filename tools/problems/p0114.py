"""114. Flatten Binary Tree to Linked List"""

PROBLEM = dict(
    num=114,
    slug='flatten-binary-tree-to-linked-list',
    title='Flatten Binary Tree to Linked List',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Flatten a binary tree **in place** into a "linked list" that uses the `right` pointers, with every `left` set to `null`, in
**preorder** order.

**Example**
```
Input:  [1,2,5,3,4,null,6]
Output: [1,null,2,null,3,null,4,null,5,null,6]
```

**Constraints**
* `0 <= n <= 2000`

**Follow-up:** O(1) extra space.
""",
    test=r"""
static FlattenTree solution;

TEST(example) {
    TreeNode* root = TreeNode::of({1, 2, 5, 3, 4, null, 6});
    solution.flatten(root);
    expectEqual({1, std::nullopt, 2, std::nullopt, 3, std::nullopt, 4, std::nullopt, 5, std::nullopt, 6},
                TreeNode::toList(root));
}

TEST(empty) { solution.flatten(nullptr); }

TEST(leftOnly) {
    TreeNode* root = TreeNode::of({1, 2});
    solution.flatten(root);
    expectEqual({1, std::nullopt, 2}, TreeNode::toList(root));
}
""",
    versions=[
        dict(
            name='Preorder list, then relink',
            idea='Record the nodes in preorder, then link each to the next.',
            approach=r"""
**Collect and relink.** A preorder traversal fills a list; then `list[i].left = null`, `list[i].right = list[i+1]`.

* Time: **O(n)** — one traversal and one relinking pass.
* Space: **O(n)** — the list of nodes.
""",
            code=r"""
class FlattenTree {
public:
    void flatten(TreeNode* root) {
        std::vector<TreeNode*> order;
        preorder(root, order);
        for (int i = 0; i < std::ssize(order); ++i) {
            order[i]->left = nullptr;
            order[i]->right = i + 1 < std::ssize(order) ? order[i + 1] : nullptr;
        }
    }

private:
    void preorder(TreeNode* n, std::vector<TreeNode*>& out) {
        if (n == nullptr) return;
        out.push_back(n);
        preorder(n->left, out);
        preorder(n->right, out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), order = [];
  (function pre(n) { if (!n) return; order.push(n); A.step(`Preorder visits ${n.val}.`, A.tree('tree', root, { hl: Object.fromEntries(order.map(x => [x.id, 'ok'])) }), A.arr('preorder list', order.map(x => x.val))); pre(n.left); pre(n.right); })(root);
  A.step('Relink: each node’s right points to the next one in the list. This used O(n) extra space.', A.list('flattened', order.map(x => x.val), { hl: order.map((_, i) => [i, 'ok']) }));
}
A.scenario('Classic', '[1,2,5,3,4,null,6]', () => run([1, 2, 5, 3, 4, null, 6]));
""",
        ),
        dict(
            name='In-place splicing (O(1) space)',
            idea='For each node with a left child, splice the left subtree between the node and its right subtree.',
            approach=r"""
**Splice like Morris traversal.** For the current node with a left child, find the rightmost node of the left subtree (the last
node of the left part in preorder). Attach the current right subtree there, move the left subtree to the right, and clear `left`.
Advance to `right`.

* Time: **O(n)** — each edge is walked a constant number of times.
* Space: **O(1)** — no stack or list.
""",
            code=r"""
class FlattenTree {
public:
    void flatten(TreeNode* root) {
        for (TreeNode* cur = root; cur != nullptr; cur = cur->right) {
            if (cur->left != nullptr) {
                TreeNode* rightmost = cur->left;
                while (rightmost->right != nullptr) rightmost = rightmost->right;
                rightmost->right = cur->right;
                cur->right = cur->left;
                cur->left = nullptr;
            }
        }
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr);
  A.step('Goal: a right-only chain in preorder. Splice each left subtree in between a node and its right subtree.', A.tree('tree', root));
  for (let cur = root; cur; cur = cur.right) {
    if (!cur.left) { A.step(`${cur.val} has no left child. Move right.`, A.tree('tree', root, { hl: { [cur.id]: 'cur' } })); continue; }
    let rm = cur.left; while (rm.right) rm = rm.right;
    A.step(`${cur.val} has a left subtree. Its rightmost node is ${rm.val}; the right subtree of ${cur.val} will hang from there.`, A.tree('tree', root, { hl: { [cur.id]: 'cur', [rm.id]: 'alt', ...(cur.right ? { [cur.right.id]: 'sel' } : {}) } }));
    rm.right = cur.right; cur.right = cur.left; cur.left = null;
    A.step(`Moved: the left subtree is now on the right of ${cur.val}, followed by the old right subtree.`, A.tree('tree', root, { hl: { [cur.id]: 'ok' } }));
  }
  A.step('The tree is a single right-leaning chain in preorder.', A.tree('tree', root));
}
A.scenario('Classic', '[1,2,5,3,4,null,6]', () => run([1, 2, 5, 3, 4, null, 6]));
""",
        ),
    ],
)
