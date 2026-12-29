"""98. Validate Binary Search Tree"""

PROBLEM = dict(
    num=98,
    slug='validate-binary-search-tree',
    title='Validate Binary Search Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Return `true` if a binary tree is a valid **BST**: every node's left subtree holds only smaller values, its right subtree only larger
values, and both subtrees are BSTs.

**Example 1**
```
Input:  [2,1,3]
Output: true
```

**Example 2**
```
Input:  [5,1,4,null,null,3,6]
Output: false   (3 is in the right subtree of 5 but smaller than 5)
```

**Constraints**
* `1 <= n <= 10^4`; `-2^31 <= Node.val <= 2^31 - 1`
""",
    test=r"""
static ValidateBST solution;

TEST(valid) { expectTrue(solution.isValidBST(TreeNode::of({2, 1, 3}))); }

TEST(deepViolation) {
    expectFalse(solution.isValidBST(TreeNode::of({5, 1, 4, null, null, 3, 6})));
    expectFalse(solution.isValidBST(TreeNode::of({5, 4, 6, null, null, 3, 7})));
}

TEST(duplicatesAndExtremes) {
    expectFalse(solution.isValidBST(TreeNode::of({2, 2, 2})));
    expectTrue(solution.isValidBST(TreeNode::of({2147483647})));
}
""",
    versions=[
        dict(
            name='In-order must increase',
            idea="A BST's in-order traversal is strictly increasing; check each value against the previous one.",
            approach=r"""
**Sorted check.** Traverse in order, keeping the previous value; any value not greater than it means the tree is not a BST.

* Time: **O(n)** — one traversal.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class ValidateBST {
    std::optional<int> prev;

public:
    bool isValidBST(TreeNode* root) {
        prev = std::nullopt;
        return inorder(root);
    }

private:
    bool inorder(TreeNode* n) {
        if (n == nullptr) return true;
        if (!inorder(n->left)) return false;
        if (prev.has_value() && n->val <= (*prev)) return false;
        prev = n->val;
        return inorder(n->right);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), seq = [], hl = {}; let prev = null, bad = false;
  (function ino(n) {
    if (!n || bad) return;
    ino(n.left); if (bad) return;
    seq.push(n.val);
    if (prev !== null && n.val <= prev) { bad = true; hl[n.id] = 'bad'; A.step(`${n.val} comes after ${prev} in order but is not larger. Not a BST.`, A.tree('tree', root, { hl }), A.arr('in-order', seq, { hl: { [seq.length - 1]: 'bad' } })); return; }
    hl[n.id] = 'ok'; prev = n.val;
    A.step(`In-order visits ${n.val}: still increasing.`, A.tree('tree', root, { hl }), A.arr('in-order', seq));
    ino(n.right);
  })(root);
  A.step(bad ? 'Invalid BST.' : 'The in-order sequence is strictly increasing. Valid BST.', A.text('Result', String(!bad), bad ? 'bad' : 'ok'));
}
A.scenario('Deep violation', '[5,4,6,null,null,3,7]', () => run([5, 4, 6, null, null, 3, 7]));
""",
        ),
        dict(
            name='Bounds recursion',
            idea='Every node must lie strictly inside the (low, high) window inherited from its ancestors.',
            approach=r"""
**Pass down bounds.** `valid(n, low, high)` requires `low < n->val < high`; the left child gets `(low, n->val)` and the right child
`(n->val, high)`. Use `long long` bounds so values equal to `INT_MIN` / `INT_MAX` work.

* Time: **O(n)** — each node is checked once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class ValidateBST {
public:
    bool isValidBST(TreeNode* root) { return valid(root, LLONG_MIN, LLONG_MAX); }

private:
    bool valid(TreeNode* n, long long low, long long high) {
        if (n == nullptr) return true;
        if (n->val <= low || n->val >= high) return false;
        return valid(n->left, low, n->val) && valid(n->right, n->val, high);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {};
  const fmt = x => (x === -Infinity ? '−∞' : x === Infinity ? '+∞' : x);
  A.step('Each node must stay strictly inside the window of values allowed by its ancestors.', A.tree('tree', root));
  const ok = (function valid(n, lo, hi) {
    if (!n) return true;
    const good = n.val > lo && n.val < hi;
    hl[n.id] = good ? 'ok' : 'bad';
    A.step(`${n.val} must be between ${fmt(lo)} and ${fmt(hi)}. ${good ? 'It is.' : 'It is not, so this is not a BST.'}`, A.tree('tree', root, { hl: { ...hl, ...(good ? { [n.id]: 'cur' } : {}) } }), A.vars({ low: fmt(lo), high: fmt(hi) }));
    return good && valid(n.left, lo, n.val) && valid(n.right, n.val, hi);
  })(root, -Infinity, Infinity);
  A.step(ok ? 'Every node respected its window. Valid BST.' : 'A node broke its window.', A.tree('tree', root, { hl }), A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Valid', '[5,3,8,1,4,7,9]', () => run([5, 3, 8, 1, 4, 7, 9]));
A.scenario('Deep violation', '[5,4,6,null,null,3,7]', () => run([5, 4, 6, null, null, 3, 7]));
""",
        ),
    ],
)
