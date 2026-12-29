"""617. Merge Two Binary Trees"""

PROBLEM = dict(
    num=617,
    slug='merge-two-binary-trees',
    title='Merge Two Binary Trees',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Merge two binary trees: overlapping nodes sum their values; a node present in only one tree is used as is. Return the merged tree.

**Example**
```
root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7] → [3,4,5,5,4,null,7]
```

**Constraints**
* `0 <= nodes <= 2000`
""",
    test=r"""
static MergeTwoBinaryTrees solution;

TEST(examples) {
    expectEqual(
        {3, 4, 5, 5, 4, std::nullopt, 7},
        TreeNode::toList(solution.mergeTrees(TreeNode::of({1, 3, 2, 5}), TreeNode::of({2, 1, 3, null, 4, null, 7}))));
    expectEqual({2, 2}, TreeNode::toList(solution.mergeTrees(TreeNode::of({1}), TreeNode::of({1, 2}))));
}
""",
    versions=[
        dict(
            name='Recursive overlay',
            idea='Overlay the trees: where both have a node, add the values; otherwise take whichever node exists.',
            approach=r"""
**Recursion.** If either side is null return the other; otherwise add the values into `t1` and merge the children pairwise.

* Time: **O(min(n, m))** — only overlapping nodes are visited.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class MergeTwoBinaryTrees {
public:
    TreeNode* mergeTrees(TreeNode* root1, TreeNode* root2) {
        if (root1 == nullptr) return root2;
        if (root2 == nullptr) return root1;
        root1->val += root2->val;
        root1->left = mergeTrees(root1->left, root2->left);
        root1->right = mergeTrees(root1->right, root2->right);
        return root1;
    }
};
""",
            trace=r"""
function run(x, y) {
  const t1 = A.mkTree(x), t2 = A.mkTree(y), hl = {};
  A.step('Overlay the second tree on the first.', A.tree('tree 1', t1), A.tree('tree 2', t2));
  const merge = (a, b) => { if (!a) return b; if (!b) return a; a.val += b.val; hl[a.id] = 'ok'; A.step(`Both trees have a node here: ${a.val - b.val} + ${b.val} = ${a.val}.`, A.tree('merged (tree 1)', t1, { hl: { ...hl, [a.id]: 'cur' } })); a.left = merge(a.left, b.left); a.right = merge(a.right, b.right); return a; };
  merge(t1, t2);
  A.step('Where only one tree had a node, that node is used as is.', A.tree('merged', t1, { hl }));
}
A.scenario('Classic', 'root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7]', () => run([1, 3, 2, 5], [2, 1, 3, null, 4, null, 7]));
""",
        ),
        dict(
            name='Stack of pairs',
            idea='Merge the second tree into the first one without recursion.',
            approach=r"""
**Iterative.** The stack holds pairs of nodes that exist in both trees. Add the values. If only the second tree has a child, hang its whole subtree into the first tree. If both have it, push the pair.

* Time: **O(min(n, m))** — one step per common node.
* Space: **O(min(n, m))** — the stack.
""",
            code=r"""
class MergeTwoBinaryTrees {
    struct Pair {
        TreeNode* a;
        TreeNode* b;
    };

public:
    TreeNode* mergeTrees(TreeNode* root1, TreeNode* root2) {
        if (root1 == nullptr) return root2;
        if (root2 == nullptr) return root1;
        std::stack<Pair> stack;
        stack.push(Pair{root1, root2});
        while (!stack.empty()) {
            Pair p = std::move(stack.top());
            stack.pop();
            p.a->val += p.b->val;
            if (p.a->right == nullptr) p.a->right = p.b->right;
            else if (p.b->right != nullptr) stack.push(Pair{p.a->right, p.b->right});
            if (p.a->left == nullptr) p.a->left = p.b->left;
            else if (p.b->left != nullptr) stack.push(Pair{p.a->left, p.b->left});
        }
        return root1;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(x, y) {
  const P = A.mkTree(x), Q = A.mkTree(y), S = [[P, Q]]; const V = (a, b, h = {}) => [A.tree('root1', P, { hl: { ...(a ? { [a.id]: 'cur' } : {}), ...h } }), A.tree('root2', Q, { hl: b ? { [b.id]: 'cur' } : {} }), A.stack('pairs', S.map(([m, n]) => `${m.val} and ${n.val}`))]; A.step('Begin with both roots.', V()); while (S.length) { const [a, b] = S.pop(), o = a.val, h = {}, T = []; a.val += b.val; for (const k of ['right', 'left']) { if (!a[k] && b[k]) { a[k] = b[k]; h[b[k].id] = 'ok'; T.push(`take over the ${k} subtree`); } else if (a[k] && b[k]) S.push([a[k], b[k]]); } A.step(`${o} + ${b.val} = ${a.val}${T.length ? `, ${T.join(' and ')}` : ''}.`, V(a, b, h)); } A.step('No pair is left.', A.tree('Result', P));
}
A.scenario('Different shapes', '[1,3,2,5] and [2,1,3,null,4,null,7]', () => run([1, 3, 2, 5], [2, 1, 3, null, 4, null, 7]));
A.scenario('Only the root is common', '[1] and [1,2]', () => run([1], [1, 2]));
""",
        ),
    ],
)
