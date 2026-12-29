"""404. Sum of Left Leaves"""

PROBLEM = dict(
    num=404,
    slug='sum-of-left-leaves',
    title='Sum of Left Leaves',
    diff='Easy',
    topic='Binary Tree DFS',
    spec=r"""
Return the sum of all **left leaves**: leaves that are the left child of their parent.

**Example**
```
[3,9,20,null,null,15,7] → 24   (9 + 15)
[1]                     → 0
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static SumOfLeftLeaves solution;

TEST(examples) {
    expectEqual(24, solution.sumOfLeftLeaves(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual(0, solution.sumOfLeftLeaves(TreeNode::of({1})));
    expectEqual(4, solution.sumOfLeftLeaves(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual(0, solution.sumOfLeftLeaves(TreeNode::of({1, null, 2})));
}
""",
    versions=[
        dict(
            name='DFS with an is-left flag',
            idea="A node is a left leaf when it is a parent's left child and has no children; pass that flag down.",
            approach=r"""
**DFS.** Recurse with a flag saying whether the node is a left child. A leaf contributes its value only when the flag is set.

* Time: **O(n)** — every node is visited once.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class SumOfLeftLeaves {
public:
    int sumOfLeftLeaves(TreeNode* root) { return dfs(root, false); }

private:
    int dfs(TreeNode* node, bool isLeft) {
        if (node == nullptr) return 0;
        if (node->left == nullptr && node->right == nullptr) return isLeft ? node->val : 0;
        return dfs(node->left, true) + dfs(node->right, false);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let sum = 0;
  A.step('Visit every node, remembering whether it is a left child.', A.tree('tree', root));
  (function dfs(n, isLeft) {
    if (!n) return;
    if (!n.left && !n.right) {
      if (isLeft) { sum += n.val; hl[n.id] = 'ok'; A.step(`${n.val} is a leaf and a left child: add it. Sum = ${sum}.`, A.tree('tree', root, { hl }), A.vars({ sum })); }
      else { hl[n.id] = 'dim'; A.step(`${n.val} is a leaf but ${n === root ? 'the root' : 'a right child'}: skip it.`, A.tree('tree', root, { hl }), A.vars({ sum })); }
      return;
    }
    dfs(n.left, true); dfs(n.right, false);
  })(root, false);
  A.step(`Sum of left leaves: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Classic', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Deeper', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Stack of nodes',
            idea='Look at the left child of every node.',
            approach=r"""
**Iterative.** The parent knows which child is on the left, so no flag is necessary. A left child without children of its own is added.

* Time: **O(n)** — every node once.
* Space: **O(h)** — the stack holds at most one waiting node per level, up to `n`.
""",
            code=r"""
class SumOfLeftLeaves {
public:
    int sumOfLeftLeaves(TreeNode* root) {
        int sum = 0;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* node = stack.top();
            stack.pop();
            TreeNode* left = node->left;
            if (left != nullptr && left->left == nullptr && left->right == nullptr) sum += left->val;
            if (node->right != nullptr) stack.push(node->right);
            if (left != nullptr) stack.push(left);
        }
        return sum;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), S = [R], L = {}; let s = 0; const W = h => [A.tree('tree', R, { hl: { ...L, ...h } }), A.stack('waiting', S.map(x => x.val)), A.vars({ sum: s })]; A.step('Begin with the root.', W({})); while (S.length) { const x = S.pop(), l = x.left, o = l && !l.left && !l.right; if (x.right) S.push(x.right); if (l) S.push(l); if (o) { s += l.val; L[l.id] = 'ok'; } A.step(`${x.val}: ${o ? `the left child ${l.val} is a leaf, add it` : l ? 'the left child is no leaf' : 'no left child'}.`, W({ [x.id]: L[x.id] || 'cur' })); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Two left leaves', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('One left leaf', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
