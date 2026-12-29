"""700. Search in a Binary Search Tree"""

PROBLEM = dict(
    num=700,
    slug='search-in-a-binary-search-tree',
    title='Search in a Binary Search Tree',
    diff='Easy',
    topic='Binary Search Tree',
    spec=r"""
Return the subtree rooted at the node whose value is `val` in a BST, or `null` if it does not exist.

**Example**
```
root = [4,2,7,1,3], val = 2 → [2,1,3],   val = 5 → null
```

**Constraints**
* `1 <= n <= 5000`
""",
    test=r"""
static SearchInBST solution;

TEST(examples) {
    expectEqual({2, 1, 3}, TreeNode::toList(solution.searchBST(TreeNode::of({4, 2, 7, 1, 3}), 2)));
    expectTrue(solution.searchBST(TreeNode::of({4, 2, 7, 1, 3}), 5) == nullptr);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Ask the child on the correct side.',
            approach=r"""
**Short form.** A missing node or a hit ends the search. Otherwise, only one of the two children can contain the value.

* Time: **O(h)** — one way down; up to `n` for a chain.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class SearchInBST {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        if (root == nullptr || root->val == val) return root;
        return searchBST(val < root->val ? root->left : root->right, val);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V, v) {
  const R = A.mkTree(V), C = []; A.step(`Search ${v}.`, A.tree('tree', R)); let x = R; for (;;) { if (!x) { A.step('The place is empty: return null through all calls.', A.tree('tree', R), A.stack('open calls', C)); A.step('Not found.', A.text('Result', 'null', 'bad')); return; } C.push(x.val); if (x.val === v) { A.step(`${v} is found.`, A.tree('tree', R, { hl: { [x.id]: 'ok' } }), A.stack('open calls', C)); A.step('Return this subtree.', A.tree('Result', x)); return; } const l = v < x.val; A.step(`${v} is ${l ? 'smaller' : 'larger'} than ${x.val}: ask the ${l ? 'left' : 'right'} child.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.stack('open calls', C)); x = l ? x.left : x.right; }
}
A.scenario('Found', 'val = 3', () => run([4, 2, 7, 1, 3], 3));
A.scenario('Missing', 'val = 5', () => run([4, 2, 7, 1, 3], 5));
""",
        ),
        dict(
            name='Iterative descent',
            idea='Compare with the current node and go left or right; the BST order tells you which way.',
            approach=r"""
**Descend.** While the node exists and differs from `val`, move to `left` if `val` is smaller, else `right`.

* Time: **O(h)** — one root-to-node path.
* Space: **O(1)** — iterative.
""",
            code=r"""
class SearchInBST {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        TreeNode* n = root;
        while (n != nullptr && n->val != val) n = val < n->val ? n->left : n->right;
        return n;
    }
};
""",
            trace=r"""
function run(arr, v) {
  const root = A.mkTree(arr); let n = root; const path = {};
  while (n && n.val !== v) { path[n.id] = 'sel'; A.step(`${v} ${v < n.val ? '<' : '>'} ${n.val}: go ${v < n.val ? 'left' : 'right'}.`, A.tree('BST', root, { hl: { ...path, [n.id]: 'cur' } })); n = v < n.val ? n.left : n.right; }
  A.step(n ? `Found ${v}.` : `Fell off the tree: ${v} is not present.`, A.tree('BST', root, { hl: n ? { ...path, [n.id]: 'ok' } : path }), A.text('Result', n ? `subtree at ${v}` : 'null', n ? 'ok' : 'bad'));
}
A.scenario('Found', 'val = 3', () => run([4, 2, 7, 1, 3], 3));
A.scenario('Missing', 'val = 5', () => run([4, 2, 7, 1, 3], 5));
""",
        ),
    ],
)
