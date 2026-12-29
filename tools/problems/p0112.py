"""112. Path Sum"""

PROBLEM = dict(
    num=112,
    slug='path-sum',
    title='Path Sum',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return `true` if the tree has a **root-to-leaf** path whose values add up to `targetSum`. A leaf has no children.

**Example 1**
```
Input:  root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22
Output: true   (5 → 4 → 11 → 2)
```

**Example 2**
```
Input:  root = [1,2,3], targetSum = 5
Output: false
```

**Constraints**
* `0 <= n <= 5000`; `-1000 <= Node.val, targetSum <= 1000`
""",
    test=r"""
static PathSum solution;

TEST(found) {
    expectTrue(solution.hasPathSum(TreeNode::of({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1}), 22));
}

TEST(notFound) { expectFalse(solution.hasPathSum(TreeNode::of({1, 2, 3}), 5)); }

TEST(empty) { expectFalse(solution.hasPathSum(nullptr, 0)); }
""",
    versions=[
        dict(
            name='Stack with sums',
            idea='Walk through the tree without recursion and store the sum for each node.',
            approach=r"""
**Iterative.** Two stacks run in parallel: one holds nodes, the other the sum from the root to this node. The order does not matter, since only the leaves are tested. Very deep trees cannot overflow the call stack.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — both stacks, about the height in practice.
""",
            code=r"""
class PathSum {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) return false;
        std::stack<TreeNode*> nodes;
        nodes.push(root);
        std::stack<int> sums;
        sums.push(root->val);
        while (!nodes.empty()) {
            TreeNode* node = nodes.top();
            nodes.pop();
            int sum = sums.top();
            sums.pop();
            if (node->left == nullptr && node->right == nullptr && sum == targetSum) return true;
            for (TreeNode* child : std::vector<TreeNode*>{node->right, node->left}) {
                if (child == nullptr) continue;
                nodes.push(child);
                sums.push(sum + child->val);
            }
        }
        return false;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V, t) {
  const R = A.mkTree(V), S = [[R, R.val]]; const W = () => A.stack('node: sum', S.map(([x, s]) => `${x.val}: ${s}`)); A.step(`Search a leaf with the sum ${t}.`, A.tree('tree', R), W()); while (S.length) { const [x, s] = S.pop(), leaf = !x.left && !x.right, o = leaf && s === t; for (const c of [x.right, x.left]) if (c) S.push([c, s + c.val]); A.step(leaf ? `Leaf ${x.val} with sum ${s}: ${o ? 'a hit' : 'no hit'}.` : `Node ${x.val} with sum ${s}: push its children.`, A.tree('tree', R, { hl: { [x.id]: o ? 'ok' : leaf ? 'bad' : 'cur' } }), W()); if (o) { A.step('A path exists.', A.text('Result', true, 'ok')); return; } } A.step('No leaf fits.', A.text('Result', false, 'bad'));
}
A.scenario('Path exists', 'sum 22', () => run([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 22));
A.scenario('No path', '[1,2,3], sum 5', () => run([1, 2, 3], 5));
""",
        ),
        dict(
            name='Recursive DFS',
            idea="Subtract each node's value from the target on the way down; a leaf must leave exactly zero.",
            approach=r"""
**Remaining sum.** At each node subtract its value. At a leaf, check whether the remainder is 0. Otherwise ask either child.

* Time: **O(n)** — each node is visited at most once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class PathSum {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) return false;
        int rest = targetSum - root->val;
        if (root->left == nullptr && root->right == nullptr) return rest == 0;
        return hasPathSum(root->left, rest) || hasPathSum(root->right, rest);
    }
};
""",
            trace=r"""
function run(arr, target) {
  const root = A.mkTree(arr), path = [];
  A.step(`Walk down, subtracting each value from ${target}. A leaf must leave exactly 0.`, A.tree('tree', root));
  function dfs(n, rest) {
    if (!n) return false;
    path.push(n.id); rest -= n.val;
    const hl = Object.fromEntries(path.map(id => [id, 'sel']));
    if (!n.left && !n.right) {
      const ok = rest === 0; hl[n.id] = ok ? 'ok' : 'bad';
      A.step(`Leaf ${n.val}: ${rest} remains. ${ok ? 'Exactly zero, so this path works.' : 'Not zero, so backtrack.'}`, A.tree('tree', root, { hl }), A.vars({ remaining: rest }));
      if (ok) return true;
    } else {
      hl[n.id] = 'cur';
      A.step(`At ${n.val}: ${rest} remains for the rest of the path.`, A.tree('tree', root, { hl }), A.vars({ remaining: rest }));
      if (dfs(n.left, rest) || dfs(n.right, rest)) return true;
    }
    path.pop(); return false;
  }
  const r = dfs(root, target);
  A.step(r ? 'Found a root-to-leaf path with the target sum.' : 'No root-to-leaf path adds up to the target.', A.tree('tree', root, { hl: Object.fromEntries(path.map(id => [id, 'ok'])) }), A.text('Result', String(r), r ? 'ok' : 'bad'));
}
A.scenario('Path exists', 'target = 22', () => run([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 22));
A.scenario('No path', '[1,2,3], target = 5', () => run([1, 2, 3], 5));
""",
        ),
    ],
)
