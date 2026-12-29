"""687. Longest Univalue Path"""

PROBLEM = dict(
    num=687,
    slug='longest-univalue-path',
    title='Longest Univalue Path',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Return the length (number of **edges**) of the longest path in a binary tree where every node has the same value. The path need not pass
through the root.

**Example**
```
[5,4,5,1,1,null,5] → 2
[1,4,5,4,4,null,5] → 2
```

**Constraints**
* `0 <= n <= 10^4`
""",
    test=r"""
static LongestUnivaluePath solution;

TEST(examples) {
    expectEqual(2, solution.longestUnivaluePath(TreeNode::of({5, 4, 5, 1, 1, null, 5})));
    expectEqual(2, solution.longestUnivaluePath(TreeNode::of({1, 4, 5, 4, 4, null, 5})));
    expectEqual(0, solution.longestUnivaluePath(nullptr));
    expectEqual(4, solution.longestUnivaluePath(TreeNode::of({1, 1, 1, 1, 1, 1})));
}
""",
    versions=[
        dict(
            name='Measure at every node',
            idea='Use each node as the highest point and measure both arms again.',
            approach=r"""
**Direct translation.** The arm lengths of a node are computed from scratch, although they contain those of the children.

* Time: **O(n²)** — for a chain of equal values; O(n log n) for a balanced tree.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class LongestUnivaluePath {
public:
    int longestUnivaluePath(TreeNode* root) {
        if (root == nullptr) return 0;
        int here = arm(root->left, root->val) + arm(root->right, root->val);
        return std::max(here, std::max(longestUnivaluePath(root->left), longestUnivaluePath(root->right)));
    }

private:
    int arm(TreeNode* node, int value) {
        if (node == nullptr || node->val != value) return 0;
        return 1 + std::max(arm(node->left, value), arm(node->right, value));
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let b = 0; const W = (x, v) => { if (!x || x.val !== v) return []; const a = W(x.left, v), c = W(x.right, v); return [x, ...(a.length >= c.length ? a : c)]; }; A.step('Measure both arms at each node.', A.tree('tree', R)); const f = x => { if (!x) return; const l = W(x.left, x.val), r = W(x.right, x.val), n = l.length + r.length, o = n > b; b = Math.max(b, n); A.step(`${x.val}: ${l.length} on the left and ${r.length} on the right${o ? ', a new maximum' : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries([...l, ...r].map(y => [y.id, 'ok'])), [x.id]: 'cur' } }), A.vars({ longest: b })); f(x.left); f(x.right); }; f(R); A.step(`${b} edge${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('Path with a bend', '[1,4,5,4,4,null,5]', () => run([1, 4, 5, 4, 4, null, 5]));
A.scenario('All equal', '[1,1,1,1,1,1]', () => run([1, 1, 1, 1, 1, 1]));
""",
        ),
        dict(
            name='DFS returning arm lengths',
            idea='Each node returns the longest same-value arm going down; a path can bend through a node using two arms.',
            approach=r"""
**Arms.** `arm(node)` is the longest downward path of equal values starting at `node`. A child's arm counts (plus one edge) only if the
child has the same value. The best path bending at `node` uses both counted arms; record the maximum and return the longer arm.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class LongestUnivaluePath {
    int best = 0;

public:
    int longestUnivaluePath(TreeNode* root) {
        best = 0;
        arm(root);
        return best;
    }

private:
    int arm(TreeNode* node) {
        if (node == nullptr) return 0;
        int l = arm(node->left), r = arm(node->right);
        l = node->left != nullptr && node->left->val == node->val ? l + 1 : 0;
        r = node->right != nullptr && node->right->val == node->val ? r + 1 : 0;
        best = std::max(best, l + r);
        return std::max(l, r);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let best = 0;
  A.step('Each node reports its longest same-value arm downward. A path may bend at a node and use two arms.', A.tree('tree', root));
  (function arm(n) {
    if (!n) return 0;
    let l = arm(n.left), r = arm(n.right);
    l = n.left && n.left.val === n.val ? l + 1 : 0; r = n.right && n.right.val === n.val ? r + 1 : 0;
    const through = l + r; if (through > best) best = through;
    hl[n.id] = through ? 'ok' : 'dim';
    A.step(`Node ${n.val}: left arm ${l}, right arm ${r}; path bending here has ${through} edge${through === 1 ? '' : 's'}. Report arm ${Math.max(l, r)} upward.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }), A.vars({ best }));
    return Math.max(l, r);
  })(root);
  A.step(`Longest univalue path: ${best} edges.`, A.text('Result', best, 'ok'));
}
A.scenario('Bends', '[1,4,5,4,4,null,5]', () => run([1, 4, 5, 4, 4, null, 5]));
""",
        ),
    ],
)
