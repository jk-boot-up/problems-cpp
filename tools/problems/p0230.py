"""230. Kth Smallest Element in a BST"""

PROBLEM = dict(
    num=230,
    slug='kth-smallest-element-in-a-bst',
    title='Kth Smallest Element in a BST',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Given the root of a BST and an integer `k`, return the `k`-th smallest value (1-indexed).

**Example 1**
```
Input:  root = [3,1,4,null,2], k = 1
Output: 1
```

**Example 2**
```
Input:  root = [5,3,6,2,4,null,null,1], k = 3
Output: 3
```

**Constraints**
* `1 <= k <= n <= 10^4`
""",
    test=r"""
static KthSmallestBST solution;

TEST(first) { expectEqual(1, solution.kthSmallest(TreeNode::of({3, 1, 4, null, 2}), 1)); }

TEST(third) { expectEqual(3, solution.kthSmallest(TreeNode::of({5, 3, 6, 2, 4, null, null, 1}), 3)); }

TEST(largest) { expectEqual(6, solution.kthSmallest(TreeNode::of({5, 3, 6, 2, 4, null, null, 1}), 6)); }
""",
    versions=[
        dict(
            name='Full in-order list',
            idea='Collect every value in sorted order, then index k − 1.',
            approach=r"""
**Collect everything.** A recursive in-order traversal fills a list; return `list[k - 1]`.

* Time: **O(n)** — the whole tree is traversed even for small k.
* Space: **O(n)** — the list.
""",
            code=r"""
class KthSmallestBST {
public:
    int kthSmallest(TreeNode* root, int k) {
        std::vector<int> values;
        inorder(root, values);
        return values[k - 1];
    }

private:
    void inorder(TreeNode* n, std::vector<int>& out) {
        if (n == nullptr) return;
        inorder(n->left, out);
        out.push_back(n->val);
        inorder(n->right, out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr, k) {
  const root = A.mkTree(arr), vals = [], hl = {};
  (function ino(n) { if (!n) return; ino(n.left); vals.push(n.val); hl[n.id] = 'sel'; A.step(`Collect ${n.val}.`, A.tree('BST', root, { hl }), A.arr('sorted values', vals)); ino(n.right); })(root);
  A.step(`The answer is values[${k - 1}] = ${vals[k - 1]}, but we visited all ${vals.length} nodes.`, A.arr('sorted values', vals, { hl: { [k - 1]: 'ok' } }), A.text('Result', vals[k - 1], 'ok'));
}
A.scenario('k = 3', '[5,3,6,2,4,null,null,1]', () => run([5, 3, 6, 2, 4, null, null, 1], 3));
""",
        ),
        dict(
            name='Iterative in-order, stop early',
            idea='Walk the BST in order and stop at the k-th visited node.',
            approach=r"""
**Stack-based in-order.** Push the left spine; pop a node (the next smallest), decrement `k`; when `k` hits 0, return it. Otherwise
push the left spine of its right child.

* Time: **O(h + k)** — descend once, then pop k nodes.
* Space: **O(h)** — the stack.
""",
            code=r"""
class KthSmallestBST {
public:
    int kthSmallest(TreeNode* root, int k) {
        std::stack<TreeNode*> stack;
        TreeNode* n = root;
        while (true) {
            for (; n != nullptr; n = n->left) stack.push(n);
            n = stack.top();
            stack.pop();
            if (--k == 0) return n->val;
            n = n->right;
        }
    }
};
""",
            trace=r"""
function run(arr, k) {
  const root = A.mkTree(arr), st = [], hl = {}; let n = root, count = 0;
  A.step(`Walk the BST in order with a stack and stop at the ${k}th node.`, A.tree('BST', root));
  while (true) {
    for (; n; n = n.left) { st.push(n); hl[n.id] = 'sel'; }
    n = st.pop(); count++;
    if (count === k) { hl[n.id] = 'ok'; A.step(`Pop ${n.val}: it is visit number ${k}. Stop here; the rest of the tree is never touched.`, A.tree('BST', root, { hl }), A.stack('stack', st.map(x => x.val)), A.text('Result', n.val, 'ok')); return; }
    hl[n.id] = 'dim';
    A.step(`Pop ${n.val}: visit number ${count}. Continue with its right subtree.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } }), A.stack('stack', st.map(x => x.val)));
    n = n.right;
  }
}
A.scenario('k = 3', '[5,3,6,2,4,null,null,1]', () => run([5, 3, 6, 2, 4, null, null, 1], 3));
""",
        ),
    ],
)
