"""530. Minimum Absolute Difference in BST"""

PROBLEM = dict(
    num=530,
    slug='minimum-absolute-difference-in-bst',
    title='Minimum Absolute Difference in BST',
    diff='Easy',
    topic='Binary Search Tree',
    spec=r"""
Given the root of a **BST**, return the minimum absolute difference between the values of any two different nodes.

**Example 1**
```
Input:  [4,2,6,1,3]
Output: 1
```

**Example 2**
```
Input:  [1,0,48,null,null,12,49]
Output: 1
```

**Constraints**
* `2 <= n <= 10^4`; `0 <= Node.val <= 10^5`
""",
    test=r"""
static MinimumDifferenceBST solution;

TEST(example1) { expectEqual(1, solution.getMinimumDifference(TreeNode::of({4, 2, 6, 1, 3}))); }

TEST(example2) { expectEqual(1, solution.getMinimumDifference(TreeNode::of({1, 0, 48, null, null, 12, 49}))); }

TEST(twoNodes) { expectEqual(7, solution.getMinimumDifference(TreeNode::of({10, 3}))); }
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Collect the values and test every difference.',
            approach=r"""
**Brute force.** This works for any tree, since the order of a search tree is not used.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the values.
""",
            code=r"""
class MinimumDifferenceBST {
public:
    int getMinimumDifference(TreeNode* root) {
        std::vector<int> values;
        collect(root, values);
        int best = INT_MAX;
        for (int i = 0; i < std::ssize(values); ++i)
            for (int j = i + 1; j < std::ssize(values); ++j) best = std::min(best, std::abs(values[i] - values[j]));
        return best;
    }

private:
    void collect(TreeNode* node, std::vector<int>& values) {
        if (node == nullptr) return;
        values.push_back(node->val);
        collect(node->left, values);
        collect(node->right, values);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = V.filter(x => x !== null); let b = Infinity; A.step('Collect the values.', A.tree('tree', R), A.arr('values', L)); for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const d = Math.abs(L[i] - L[j]), n = d < b; b = Math.min(b, d); A.step(`${L[i]} and ${L[j]}: difference ${d}${n ? ', a new minimum' : ''}.`, A.arr('values', L, { hl: { [i]: n ? 'ok' : 'cur', [j]: n ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five nodes', '[4,2,6,1,3]', () => run([4, 2, 6, 1, 3]));
A.scenario('Wide gaps', '[1,0,48,null,null,12,49]', () => run([1, 0, 48, null, null, 12, 49]));
""",
        ),
        dict(
            name='In-order with previous value',
            idea='In-order traversal of a BST is sorted, so the closest pair is always adjacent in that order.',
            approach=r"""
**Sorted order.** An in-order traversal visits values in increasing order; compare each value with the previous one and keep the smallest gap.

* Time: **O(n)** — one traversal.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class MinimumDifferenceBST {
    std::optional<int> prev;
    int best = 0;

public:
    int getMinimumDifference(TreeNode* root) {
        prev = std::nullopt;
        best = INT_MAX;
        inorder(root);
        return best;
    }

private:
    void inorder(TreeNode* n) {
        if (n == nullptr) return;
        inorder(n->left);
        if (prev.has_value()) best = std::min(best, n->val - (*prev));
        prev = n->val;
        inorder(n->right);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), seq = [], hl = {}; let prev = null, best = Infinity;
  A.step('In-order traversal of a BST gives the values in sorted order, so only neighbours in that order need comparing.', A.tree('BST', root));
  (function ino(n) {
    if (!n) return;
    ino(n.left);
    seq.push(n.val); hl[n.id] = 'ok';
    if (prev !== null) { const d = n.val - prev, nb = d < best; if (nb) best = d; A.step(`Visit ${n.val}. The gap to the previous value ${prev} is ${d}.${nb ? ' New minimum.' : ''}`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } }), A.arr('in-order', seq, { hl: { [seq.length - 2]: 'sel', [seq.length - 1]: 'cur' } }), A.vars({ best })); }
    else A.step(`Visit ${n.val}, the smallest value.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } }), A.arr('in-order', seq));
    prev = n.val;
    ino(n.right);
  })(root);
  A.step(`The minimum difference is ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', '[4,2,6,1,3]', () => run([4, 2, 6, 1, 3]));
A.scenario('Wide gaps', '[1,0,48,null,null,12,49]', () => run([1, 0, 48, null, null, 12, 49]));
""",
        ),
    ],
)
