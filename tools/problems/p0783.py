"""783. Minimum Distance Between BST Nodes"""

PROBLEM = dict(
    num=783,
    slug='minimum-distance-between-bst-nodes',
    title='Minimum Distance Between BST Nodes',
    diff='Easy',
    topic='Binary Search Tree',
    spec=r"""
Return the minimum difference between the values of any two different nodes of a BST.

**Example**
```
[4,2,6,1,3] → 1,   [1,0,48,null,null,12,49] → 1
```

**Constraints**
* `2 <= n <= 100`
""",
    test=r"""
static MinimumDistanceBST solution;

TEST(examples) {
    expectEqual(1, solution.minDiffInBST(TreeNode::of({4, 2, 6, 1, 3})));
    expectEqual(1, solution.minDiffInBST(TreeNode::of({1, 0, 48, null, null, 12, 49})));
    expectEqual(1, solution.minDiffInBST(TreeNode::of({90, 69, null, 49, 89, null, 52})));
}
""",
    versions=[
        dict(
            name='Sorted list',
            idea='Write all values in order and compare the neighbours.',
            approach=r"""
**Two steps.** The in-order traversal of a search tree delivers sorted values. In a sorted list, the smallest difference lies between two neighbours.

* Time: **O(n)** — traversal and one pass.
* Space: **O(n)** — the values.
""",
            code=r"""
class MinimumDistanceBST {
public:
    int minDiffInBST(TreeNode* root) {
        std::vector<int> values;
        collect(root, values);
        int best = INT_MAX;
        for (int i = 1; i < std::ssize(values); ++i) best = std::min(best, values[i] - values[i - 1]);
        return best;
    }

private:
    void collect(TreeNode* node, std::vector<int>& values) {
        if (node == nullptr) return;
        collect(node->left, values);
        values.push_back(node->val);
        collect(node->right, values);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = []; const f = x => { if (!x) return; f(x.left); L.push(x.val); A.step(`Write ${x.val}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.arr('values', L, { hl: { [L.length - 1]: 'ok' } })); f(x.right); }; A.step('Visit the nodes in order.', A.tree('tree', R)); f(R); let b = Infinity; for (let i = 1; i < L.length; i++) { const d = L[i] - L[i - 1], n = d < b; b = Math.min(b, d); A.step(`${L[i]} - ${L[i - 1]} = ${d}${n ? ', a new minimum' : ''}.`, A.arr('values', L, { hl: { [i - 1]: n ? 'ok' : 'cur', [i]: n ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five nodes', '[4,2,6,1,3]', () => run([4, 2, 6, 1, 3]));
A.scenario('Wide gaps', '[20,8,35,null,13]', () => run([20, 8, 35, null, 13]));
""",
        ),
        dict(
            name='In-order with previous value',
            idea='In-order traversal visits BST values in sorted order; the minimum gap is between neighbours.',
            approach=r"""
**Sorted neighbours.** Iterative in-order traversal; compare each value with the previous one.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the stack.
""",
            code=r"""
class MinimumDistanceBST {
public:
    int minDiffInBST(TreeNode* root) {
        std::stack<TreeNode*> stack;
        TreeNode* cur = root;
        std::optional<int> prev = std::nullopt;
        int best = INT_MAX;
        while (cur != nullptr || !stack.empty()) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            if (prev.has_value()) best = std::min(best, cur->val - (*prev));
            prev = cur->val;
            cur = cur->right;
        }
        return best;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), seq = [], hl = {}; let prev = null, best = Infinity;
  (function ino(n) { if (!n) return; ino(n.left); seq.push(n.val); hl[n.id] = 'ok'; if (prev !== null) { best = Math.min(best, n.val - prev); } A.step(prev === null ? `Smallest value: ${n.val}.` : `${n.val} − ${prev} = ${n.val - prev}. Minimum so far ${best}.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } }), A.arr('in-order', seq)); prev = n.val; ino(n.right); })(root);
  A.step(`Minimum distance: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', '[4,2,6,1,3]', () => run([4, 2, 6, 1, 3]));
""",
        ),
    ],
)
