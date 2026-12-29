"""337. House Robber III"""

PROBLEM = dict(
    num=337,
    slug='house-robber-iii',
    title='House Robber III',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Houses form a binary tree; robbing two directly-linked houses (parent and child) triggers the alarm. Return the maximum amount you can rob.

**Example**
```
[3,2,3,null,3,null,1] → 7   (3 + 3 + 1)
[3,4,5,1,3,null,1]    → 9   (4 + 5)
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static HouseRobberIII solution;

TEST(examples) {
    expectEqual(7, solution.rob(TreeNode::of({3, 2, 3, null, 3, null, 1})));
    expectEqual(9, solution.rob(TreeNode::of({3, 4, 5, 1, 3, null, 1})));
}
""",
    versions=[
        dict(
            name='Recursion with grandchildren',
            idea="Rob a node and its grandchildren, or both children's subtrees.",
            approach=r"""
**Direct translation.** If a house is robbed, its children are forbidden, so continue with the grandchildren. Otherwise, add the best results of both children. The grandchildren are solved twice each time: once directly and once through their parents.

* Time: **O(2ʰ · n)** — in the worst case, the repeated calls double with each level.
* Space: **O(h)** — recursion depth, up to `n` for a chain.
""",
            code=r"""
class HouseRobberIII {
public:
    int rob(TreeNode* root) {
        if (root == nullptr) return 0;
        int with = root->val;
        if (root->left != nullptr) with += rob(root->left->left) + rob(root->left->right);
        if (root->right != nullptr) with += rob(root->right->left) + rob(root->right->right);
        return std::max(with, rob(root->left) + rob(root->right));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let c = 0; const g = x => { if (!x) return [0, []]; c++; let w = x.val, W = [x.id]; for (const k of [x.left, x.right]) if (k) for (const e of [k.left, k.right]) { const [v, I] = g(e); w += v; W.push(...I); } const [a, P] = g(x.left), [b, Q] = g(x.right); return w > a + b ? [w, W, w, a + b] : [a + b, [...P, ...Q], w, a + b]; }; A.step('Compare robbing a node with leaving it.', A.tree('tree', R)); const f = x => { if (!x) return; f(x.left); f(x.right); const [v, I, w, o] = g(x); A.step(`Node ${x.val}: with it ${w}, without it ${o}. Best ${v}.`, A.tree('tree', R, { hl: { [x.id]: 'cur', ...Object.fromEntries(I.map(i => [i, 'ok'])) } })); }; f(R); c = 0; const r = g(R); A.step(`The recursion from the root alone needs ${c} calls on nodes.`, A.vars({ calls: c })); A.step(`Largest sum ${r[0]}.`, A.tree('tree', R, { hl: Object.fromEntries(r[1].map(i => [i, 'ok'])) }), A.text('Result', r[0], 'ok'));
}
A.scenario('Leave the root', '[3,4,5,1,3,null,1]', () => run([3, 4, 5, 1, 3, null, 1]));
A.scenario('Rob the root', '[3,2,3,null,3,null,1]', () => run([3, 2, 3, null, 3, null, 1]));
""",
        ),
        dict(
            name='Post-order pair DP',
            idea='Each node returns two numbers: the best total if it is robbed, and if it is not.',
            approach=r"""
**Pair per node.** `rob(n)` returns `[take, skip]`: `take = n->val + left.skip + right.skip`, `skip = max(left) + max(right)`.
The answer is `max(rob(root))`.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class HouseRobberIII {
public:
    int rob(TreeNode* root) {
        std::vector<int> r = dfs(root);
        return std::max(r[0], r[1]);
    }

private:
    /** Returns {best if this node is robbed, best if it is not}. */
    std::vector<int> dfs(TreeNode* n) {
        if (n == nullptr) return {0, 0};
        std::vector<int> l = dfs(n->left);
        std::vector<int> r = dfs(n->right);
        int take = n->val + l[1] + r[1];
        int skip = std::max(l[0], l[1]) + std::max(r[0], r[1]);
        return {take, skip};
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {};
  (function dfs(n) {
    if (!n) return [0, 0];
    const l = dfs(n.left), r = dfs(n.right), take = n.val + l[1] + r[1], skip = Math.max(...l) + Math.max(...r);
    hl[n.id] = take >= skip ? 'ok' : 'sel';
    A.step(`${n.val}: rob it → ${n.val} + children skipped (${l[1]} + ${r[1]}) = ${take}; skip it → best of each child = ${skip}.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }), A.vars({ node: n.val, take, skip }));
    return [take, skip];
  })(root);
  A.step('Green nodes prefer being robbed; blue nodes prefer being skipped. The root takes the better of its two numbers.', A.tree('tree', root, { hl }));
}
A.scenario('Classic', '[3,4,5,1,3,null,1]', () => run([3, 4, 5, 1, 3, null, 1]));
""",
        ),
    ],
)
