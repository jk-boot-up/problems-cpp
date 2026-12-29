"""124. Binary Tree Maximum Path Sum"""

PROBLEM = dict(
    num=124,
    slug='binary-tree-maximum-path-sum',
    title='Binary Tree Maximum Path Sum',
    diff='Hard',
    topic='Binary Tree General',
    spec=r"""
A **path** is a sequence of nodes connected by edges, each node used at most once; it need not pass through the root. Return the
maximum sum of node values over all non-empty paths.

**Example 1**
```
Input:  [1,2,3]
Output: 6   (2 → 1 → 3)
```

**Example 2**
```
Input:  [-10,9,20,null,null,15,7]
Output: 42   (15 → 20 → 7)
```

**Constraints**
* `1 <= n <= 3 * 10^4`; `-1000 <= Node.val <= 1000`
""",
    test=r"""
static MaximumPathSum solution;

TEST(small) { expectEqual(6, solution.maxPathSum(TreeNode::of({1, 2, 3}))); }

TEST(avoidsRoot) { expectEqual(42, solution.maxPathSum(TreeNode::of({-10, 9, 20, null, null, 15, 7}))); }

TEST(allNegative) {
    expectEqual(-3, solution.maxPathSum(TreeNode::of({-3})));
    expectEqual(-1, solution.maxPathSum(TreeNode::of({-2, -1})));
}
""",
    versions=[
        dict(
            name='Test every node as the top',
            idea='For each node, compute the best way down on both sides from the beginning.',
            approach=r"""
**Brute force.** Every path has a highest node. For each node, add its value and the best non-negative ways down to the left and to the right. The ways down are computed again for every node, although they were already visited.

* Time: **O(n · h)** — each node is visited once for each of its ancestors; O(n²) for a chain.
* Space: **O(h)** — recursion depth, `h` is the height.
""",
            code=r"""
class MaximumPathSum {
public:
    int maxPathSum(TreeNode* root) {
        int best = root->val + std::max(0, down(root->left)) + std::max(0, down(root->right));
        if (root->left != nullptr) best = std::max(best, maxPathSum(root->left));
        if (root->right != nullptr) best = std::max(best, maxPathSum(root->right));
        return best;
    }

private:
    int down(TreeNode* node) {
        if (node == nullptr) return 0;
        return node->val + std::max(0, std::max(down(node->left), down(node->right)));
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let b = -Infinity, w = 0; const d = (x, H) => { if (!x) return 0; w++; const l = d(x.left, []), r = d(x.right, []); return x.val + Math.max(0, l, r); }; const way = x => { const P = []; while (x) { P.push(x.id); const l = d2(x.left), r = d2(x.right); if (Math.max(l, r) <= 0) break; x = l > r ? x.left : x.right; } return P; }, d2 = x => (x ? x.val + Math.max(0, d2(x.left), d2(x.right)) : 0); A.step('Every node can be the top of the path.', A.tree('tree', R)); const f = x => { if (!x) return; const l = Math.max(0, d(x.left)), r = Math.max(0, d(x.right)), s = x.val + l + r; b = Math.max(b, s); const H = {}; if (l) way(x.left).forEach(i => (H[i] = 'ok')); if (r) way(x.right).forEach(i => (H[i] = 'ok')); A.step(`Top ${x.val}: ${x.val} + ${l} + ${r} = ${s}.`, A.tree('tree', R, { hl: { ...H, [x.id]: 'cur' } }), A.vars({ best: b, 'nodes visited': w })); f(x.left); f(x.right); }; f(R); A.step(`Largest sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Path avoids the root', '[-10,9,20,null,null,15,7]', () => run([-10, 9, 20, null, null, 15, 7]));
A.scenario('Path through the root', '[4,11,-3,7,2,null,8]', () => run([4, 11, -3, 7, 2, null, 8]));
""",
        ),
        dict(
            name='Post-order DFS with gains',
            idea='Each node reports its best downward branch; the best path through it is the node plus both non-negative branches.',
            approach=r"""
**Gain per node.** `gain(n)` = the best sum of a path that starts at `n` and goes down one side: `n->val + max(0, gain(left), gain(right))`.
While computing it, the best path that **bends** at `n` is `n->val + max(0, gain(left)) + max(0, gain(right))`; keep the maximum
over all nodes. Negative branches are dropped (max with 0).

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class MaximumPathSum {
    int best = 0;

public:
    int maxPathSum(TreeNode* root) {
        best = INT_MIN;
        gain(root);
        return best;
    }

private:
    int gain(TreeNode* n) {
        if (n == nullptr) return 0;
        int left = std::max(0, gain(n->left));
        int right = std::max(0, gain(n->right));
        best = std::max(best, n->val + left + right);
        return n->val + std::max(left, right);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr); let best = -Infinity; const done = {};
  A.step('Each node reports its best downward branch (its gain). The best path that bends at a node uses both branches.', A.tree('tree', root), A.vars({ best: '-∞' }));
  (function gain(n) {
    if (!n) return 0;
    const l = Math.max(0, gain(n.left)), r = Math.max(0, gain(n.right)), through = n.val + l + r;
    const nb = through > best; if (nb) best = through;
    done[n.id] = nb ? 'ok' : 'sel';
    A.step(`${n.val}: left gain ${l}, right gain ${r}. A path bending here sums to ${through}${nb ? ', a new best' : ''}. ${n.val} reports gain ${n.val + Math.max(l, r)} to its parent.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }), A.vars({ gain: n.val + Math.max(l, r), best }));
    return n.val + Math.max(l, r);
  })(root);
  A.step(`The maximum path sum is ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Path avoids the root', '[-10,9,20,null,null,15,7]', () => run([-10, 9, 20, null, null, 15, 7]));
A.scenario('Small', '[1,2,3]', () => run([1, 2, 3]));
""",
        ),
    ],
)
