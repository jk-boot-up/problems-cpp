"""1339. Maximum Product of Splitted Binary Tree"""

PROBLEM = dict(
    num=1339,
    slug='maximum-product-of-splitted-binary-tree',
    title='Maximum Product of Splitted Binary Tree',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Remove one edge of a binary tree. Return the largest product of the sums of both parts, modulo `10^9 + 7` (first maximize, then take the remainder).

**Example**
```
[1,2,3,4,5,6]                   → 110   (11 · 10)
[1,null,2,3,4,null,null,5,6]    → 90    (15 · 6)
```

**Constraints**
* `2` to `5 * 10^4` nodes, values from `1` to `10^4`
""",
    test=r"""
static MaximumSplitProduct solution;

TEST(examples) {
    expectEqual(110, solution.maxProduct(TreeNode::of({1, 2, 3, 4, 5, 6})));
    expectEqual(90, solution.maxProduct(TreeNode::of({1, null, 2, 3, 4, null, null, 5, 6})));
    expectEqual(1, solution.maxProduct(TreeNode::of({1, 1})));
}
""",
    versions=[
        dict(
            name='Sum every part again',
            idea='Compute the sum of the subtree from the beginning for each edge.',
            approach=r"""
**Brute force.** Go to each node and add up its subtree with a separate recursion.

* Time: **O(n²)** — in a chain, all sums together take quadratic time; O(n log n) in a balanced tree.
* Space: **O(n)** — recursion depth in the worst case.
""",
            code=r"""
class MaximumSplitProduct {
    long long best = 0;

public:
    int maxProduct(TreeNode* root) {
        best = 0;
        visit(root, sum(root));
        return static_cast<int>(best % 1'000'000'007);
    }

private:
    void visit(TreeNode* node, long long total) {
        if (node == nullptr) return;
        long long part = sum(node);
        best = std::max(best, part * (total - part));
        visit(node->left, total);
        visit(node->right, total);
    }

    long long sum(TreeNode* node) { return node == nullptr ? 0 : node->val + sum(node->left) + sum(node->right); }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const R = A.mkTree(a); let b = 0, w = 0; const s = n => { if (!n) return 0; w++; return n.val + s(n.left) + s(n.right); }; const t = s(R); A.step(`The whole tree has the sum ${t}.`, A.tree('tree', R)); const f = n => { if (!n) return; if (n !== R) { const h = {}; (function g(m) { if (!m) return; h[m.id] = 'ok'; g(m.left); g(m.right); })(n); const p = s(n); b = Math.max(b, p * (t - p)); A.step(`Cut above ${n.val}: ${p} · ${t - p} = ${p * (t - p)}.`, A.tree('tree', R, { hl: h }), A.vars({ best: b, 'visited nodes': w })); } f(n.left); f(n.right); }; f(R); A.step(`Largest product ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Complete tree', '6 nodes', () => run([1, 2, 3, 4, 5, 6]));
""",
        ),
        dict(
            name='All subtree sums',
            idea='Removing the edge above a node separates exactly its subtree.',
            approach=r"""
**One traversal, then compare.** A post-order traversal gives the sum of each subtree; the last one is the total. For each sum `p`, the other part has `total - p`. The largest product is at most about `6 · 10^16` and fits into a `long long`.

* Time: **O(n)** — one traversal and one pass over the sums.
* Space: **O(n)** — the list of sums.
""",
            code=r"""
class MaximumSplitProduct {
public:
    int maxProduct(TreeNode* root) {
        std::vector<int> sums;
        long long total = sum(root, sums), best = 0;
        for (int part : sums) best = std::max(best, part * (total - part));
        return static_cast<int>(best % 1'000'000'007);
    }

private:
    int sum(TreeNode* node, std::vector<int>& sums) {
        if (node == nullptr) return 0;
        int s = node->val + sum(node->left, sums) + sum(node->right, sums);
        sums.push_back(s);
        return s;
    }
};
""",
            trace=r"""
function run(a) {
  const R = A.mkTree(a), S = [], D = {}; A.step('First compute the sum of each subtree.', A.tree('tree', R)); const f = n => { if (!n) return 0; const s = n.val + f(n.left) + f(n.right); S.push([s, n]); D[n.id] = 'ok'; A.step(`Subtree of ${n.val}: sum ${s}.`, A.tree('tree', R, { hl: { ...D, [n.id]: 'cur' } }), A.arr('sums', S.map(x => x[0]))); return s; }; const t = f(R); let b = 0, y = null; S.forEach(([s, n], i) => { const p = s * (t - s); if (p > b) { b = p; y = n; } if (n !== R) A.step(`${s} · ${t - s} = ${p}.`, A.arr('sums', S.map(x => x[0]), { hl: { [i]: 'cur' } }), A.vars({ total: t, best: b })); }); const h = {}; (function g(n) { if (!n) return; h[n.id] = 'ok'; g(n.left); g(n.right); })(y); A.step(`Cut off the subtree of ${y.val}: ${b}.`, A.tree('tree', R, { hl: h }), A.text('Result', b, 'ok'));
}
A.scenario('Complete tree', '6 nodes', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Leaning to the right', '6 nodes', () => run([1, null, 2, 3, 4, null, null, 5, 6]));
""",
        ),
    ],
)
