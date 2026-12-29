"""701. Insert into a Binary Search Tree"""

PROBLEM = dict(
    num=701,
    slug='insert-into-a-binary-search-tree',
    title='Insert into a Binary Search Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Insert `val` (not already present) into a BST and return the root. Any valid BST is accepted.

**Example**
```
root = [4,2,7,1,3], val = 5 → [4,2,7,1,3,5]
```

**Constraints**
* `0 <= n <= 10^4`
""",
    test=r"""
static InsertIntoBST solution;

TEST(examples) {
    expectEqual({4, 2, 7, 1, 3, 5}, TreeNode::toList(solution.insertIntoBST(TreeNode::of({4, 2, 7, 1, 3}), 5)));
    expectEqual({5}, TreeNode::toList(solution.insertIntoBST(nullptr, 5)));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Insert into the correct subtree and hang the result back.',
            approach=r"""
**Short form.** An empty place becomes the new node. Otherwise, the call replaces the child by the result of the insertion, which is the same node in most cases.

* Time: **O(h)** — one way down; up to `n` for a chain.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class InsertIntoBST {
public:
    TreeNode* insertIntoBST(TreeNode* root, int val) {
        if (root == nullptr) return new TreeNode(val);
        if (val < root->val) root->left = insertIntoBST(root->left, val);
        else root->right = insertIntoBST(root->right, val);
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V, v) {
  const R = A.mkTree(V), P = []; let x = R; A.step(`Insert ${v}.`, A.tree('tree', R)); for (;;) { const l = v < x.val; P.push(x); A.step(`${v} is ${l ? 'smaller' : 'larger'} than ${x.val}: call for the ${l ? 'left' : 'right'} child.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.stack('open calls', P.map(p => p.val))); const c = l ? x.left : x.right; if (!c) { const n = A.node(v); if (l) x.left = n; else x.right = n; A.step(`An empty place: create the node ${v}.`, A.tree('tree', R, { hl: { [n.id]: 'ok' } }), A.stack('open calls', P.map(p => p.val))); break; } x = c; } while (P.length > 1) { const c = P.pop(); A.step(`Return ${c.val} to ${P.at(-1).val}.`, A.tree('tree', R, { hl: { [c.id]: 'sel', [P.at(-1).id]: 'cur' } }), A.stack('open calls', P.map(p => p.val))); } A.step('Done.', A.tree('Result', R));
}
A.scenario('Insert 5', '[4,2,7,1,3]', () => run([4, 2, 7, 1, 3], 5));
A.scenario('Insert 0', '[4,2,7,1,3]', () => run([4, 2, 7, 1, 3], 0));
""",
        ),
        dict(
            name='Iterative descent',
            idea='Walk down as if searching for the value; attach it where the search falls off the tree.',
            approach=r"""
**Search, then attach.** Descend left or right; when the chosen child is null, place the new node there.

* Time: **O(h)** — one root-to-leaf path.
* Space: **O(1)** — iterative.
""",
            code=r"""
class InsertIntoBST {
public:
    TreeNode* insertIntoBST(TreeNode* root, int val) {
        TreeNode* node = new TreeNode(val);
        if (root == nullptr) return node;
        TreeNode* n = root;
        while (true) {
            if (val < n->val) {
                if (n->left == nullptr) {
                    n->left = node;
                    break;
                }
                n = n->left;
            } else {
                if (n->right == nullptr) {
                    n->right = node;
                    break;
                }
                n = n->right;
            }
        }
        return root;
    }
};
""",
            trace=r"""
function run(arr, v) {
  const root = A.mkTree(arr); let n = root; const path = {};
  while (true) {
    path[n.id] = 'sel';
    const left = v < n.val, child = left ? n.left : n.right;
    if (!child) { const node = A.node(v); if (left) n.left = node; else n.right = node; A.step(`${v} ${left ? '<' : '>'} ${n.val} and that side is empty: attach ${v} as the ${left ? 'left' : 'right'} child.`, A.tree('BST', root, { hl: { ...path, [node.id]: 'ok' } })); return; }
    A.step(`${v} ${left ? '<' : '>'} ${n.val}: go ${left ? 'left' : 'right'}.`, A.tree('BST', root, { hl: { ...path, [n.id]: 'cur' } }));
    n = child;
  }
}
A.scenario('Insert 5', 'root = [4,2,7,1,3]', () => run([4, 2, 7, 1, 3], 5));
""",
        ),
    ],
)
