"""450. Delete Node in a BST"""

PROBLEM = dict(
    num=450,
    slug='delete-node-in-a-bst',
    title='Delete Node in a BST',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Delete the node with value `key` from a BST (if present) and return the root of the still-valid BST.

**Example**
```
root = [5,3,6,2,4,null,7], key = 3 → [5,4,6,2,null,null,7]  (or [5,2,6,null,4,null,7])
```

**Constraints**
* `0 <= n <= 10^4`; values are unique.
""",
    test=r"""
static DeleteNodeInBST solution;

static void inorder(TreeNode* n, std::vector<int>& out) {
    if (n == nullptr) return;
    inorder(n->left, out);
    out.push_back(n->val);
    inorder(n->right, out);
}

static std::vector<int> afterDelete(int key, const std::vector<std::optional<int>>& tree) {
    std::vector<int> out;
    inorder(solution.deleteNode(TreeNode::of(tree), key), out);
    return out;
}

TEST(twoChildren) { expectEqual({2, 4, 5, 6, 7}, afterDelete(3, {5, 3, 6, 2, 4, null, 7})); }

TEST(leafRootAndMissing) {
    expectEqual({2, 3, 4, 5, 6}, afterDelete(7, {5, 3, 6, 2, 4, null, 7}));
    expectEqual({2, 3, 4, 6, 7}, afterDelete(5, {5, 3, 6, 2, 4, null, 7}));
    expectEqual({2, 3, 4, 5, 6, 7}, afterDelete(0, {5, 3, 6, 2, 4, null, 7}));
}
""",
    versions=[
        dict(
            name='Rebuild from the values',
            idea='Read all values in order, leave out the key, and build a balanced tree.',
            approach=r"""
**New tree.** An in-order walk returns the values sorted. The middle value of the rest becomes the root, and both halves become its subtrees. This is correct, but touches every node, although only one should disappear.

* Time: **O(n)** — read and build all nodes.
* Space: **O(n)** — the values and the new tree.
""",
            code=r"""
class DeleteNodeInBST {
public:
    TreeNode* deleteNode(TreeNode* root, int key) {
        std::vector<int> values;
        collect(root, key, values);
        return build(values, 0, static_cast<int>(values.size()));
    }

private:
    void collect(TreeNode* node, int key, std::vector<int>& values) {
        if (node == nullptr) return;
        collect(node->left, key, values);
        if (node->val != key) values.push_back(node->val);
        collect(node->right, key, values);
    }

    TreeNode* build(const std::vector<int>& values, int from, int end) {
        if (from == end) return nullptr;
        int middle = std::midpoint(from, end);
        TreeNode* node = new TreeNode(values[middle]);
        node->left = build(values, from, middle);
        node->right = build(values, middle + 1, end);
        return node;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(T, k) {
  const R = A.mkTree(T), V = [], D = {}; A.step(`Read the values in order without ${k}.`, A.tree('tree', R)); const c = x => { if (!x) return; c(x.left); const o = x.val === k; if (!o) V.push(x.val); D[x.id] = o ? 'bad' : 'ok'; A.step(o ? `Leave out ${k}.` : `Collect ${x.val}.`, A.tree('tree', R, { hl: { ...D, [x.id]: o ? 'bad' : 'cur' } }), A.arr('values', V)); c(x.right); }; c(R); const N = { r: null }; const b = (f, e, set) => { if (f === e) return; const m = (f + e) >> 1, x = A.node(V[m]); set(x); A.step(`The middle ${V[m]} becomes a root.`, A.arr('values', V, { range: [f, e - 1], hl: { [m]: 'cur' } }), A.tree('new tree', N.r, { hl: { [x.id]: 'ok' } })); b(f, m, y => (x.left = y)); b(m + 1, e, y => (x.right = y)); }; b(0, V.length, x => (N.r = x)); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Two children', 'delete 3', () => run([5, 3, 6, 2, 4, null, 7], 3));
A.scenario('Delete the root', 'delete 5', () => run([5, 3, 6], 5));
""",
        ),
        dict(
            name='Recursive delete with successor',
            idea='Find the node; if it has two children, replace its value with its in-order successor and delete that successor instead.',
            approach=r"""
**Three cases.** Recurse toward `key`. A node with no left child is replaced by its right child (and vice versa). A node with two children
copies the smallest value of its right subtree (the in-order successor) and deletes that value from the right subtree.

* Time: **O(h)** — one walk down, plus one walk to the successor.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class DeleteNodeInBST {
public:
    TreeNode* deleteNode(TreeNode* root, int key) {
        if (root == nullptr) return nullptr;
        if (key < root->val) {
            root->left = deleteNode(root->left, key);
        } else if (key > root->val) {
            root->right = deleteNode(root->right, key);
        } else {
            if (root->left == nullptr) return root->right;
            if (root->right == nullptr) return root->left;
            TreeNode* succ = root->right;
            while (succ->left != nullptr) succ = succ->left;
            root->val = succ->val;
            root->right = deleteNode(root->right, succ->val);
        }
        return root;
    }
};
""",
            trace=r"""
function run(arr, key) {
  let root = A.mkTree(arr);
  const del = (n, k) => {
    if (!n) return null;
    if (k < n.val) { A.step(`${k} < ${n.val}: go left.`, A.tree('BST', root, { hl: { [n.id]: 'cur' } })); n.left = del(n.left, k); return n; }
    if (k > n.val) { A.step(`${k} > ${n.val}: go right.`, A.tree('BST', root, { hl: { [n.id]: 'cur' } })); n.right = del(n.right, k); return n; }
    if (!n.left || !n.right) { A.step(`Found ${k}. It has ${!n.left && !n.right ? 'no children: just remove it' : 'one child: that child takes its place'}.`, A.tree('BST', root, { hl: { [n.id]: 'bad' } })); return n.left || n.right; }
    let s = n.right; while (s.left) s = s.left;
    A.step(`Found ${k} with two children. Its in-order successor is ${s.val}, the smallest value on its right. Copy ${s.val} here, then delete it from the right subtree.`, A.tree('BST', root, { hl: { [n.id]: 'bad', [s.id]: 'alt' } }));
    n.val = s.val; n.right = del(n.right, s.val); return n;
  };
  root = del(root, key);
  A.step('The tree is still a valid BST.', A.tree('BST', root));
}
A.scenario('Two children', 'delete 3 from [5,3,6,2,4,null,7]', () => run([5, 3, 6, 2, 4, null, 7], 3));
A.scenario('Leaf', 'delete 7', () => run([5, 3, 6, 2, 4, null, 7], 7));
""",
        ),
    ],
)
