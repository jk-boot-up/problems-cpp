"""2265. Count Nodes Equal to Average of Subtree"""

PROBLEM = dict(
    num=2265,
    slug='count-nodes-equal-to-average-of-subtree',
    title='Count Nodes Equal to Average of Subtree',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Return how many nodes have a value equal to the average of all values in their subtree (rounded down, the node included).

**Example**
```
[4,8,5,0,1,null,6] → 5
[1]                → 1
```

**Constraints**
* `1 <= number of nodes <= 1000`
""",
    test=r"""
static AverageOfSubtree solution;

TEST(examples) {
    expectEqual(5, solution.averageOfSubtree(TreeNode::of({4, 8, 5, 0, 1, null, 6})));
    expectEqual(1, solution.averageOfSubtree(TreeNode::of({1})));
    expectEqual(1, solution.averageOfSubtree(TreeNode::of({1, null, 3, null, 9})));
}
""",
    versions=[
        dict(
            name='Compute each subtree anew',
            idea='For every node, add up its whole subtree separately.',
            approach=r"""
**Two recursions.** Simple, but the lower nodes are added again for each node above them.

* Time: **O(n · h)** — each node is added once per ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class AverageOfSubtree {
public:
    int averageOfSubtree(TreeNode* root) {
        if (root == nullptr) return 0;
        int own = root->val == sum(root) / size(root) ? 1 : 0;
        return own + averageOfSubtree(root->left) + averageOfSubtree(root->right);
    }

private:
    int sum(TreeNode* node) { return node == nullptr ? 0 : node->val + sum(node->left) + sum(node->right); }

    int size(TreeNode* node) { return node == nullptr ? 0 : 1 + size(node->left) + size(node->right); }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const R = A.mkTree(a); let c = 0, w = 0; A.step('Add up the subtree of each node.', A.tree('tree', R)); const L = n => (n ? [n, ...L(n.left), ...L(n.right)] : []); for (const n of L(R)) { const S = L(n), s = S.reduce((t, x) => t + x.val, 0), m = Math.floor(s / S.length), o = m === n.val; w += S.length; if (o) c++; A.step(`Node ${n.val}: ⌊${s} / ${S.length}⌋ = ${m}${o ? ', equal' : ', different'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(S.map(x => [x.id, 'sel'])), [n.id]: o ? 'ok' : 'bad' } }), A.vars({ count: c, 'nodes added': w })); } A.step(`${c} node${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Six nodes', '[4,8,5,0,1,null,6]', () => run([4, 8, 5, 0, 1, null, 6]));
""",
        ),
        dict(
            name='Sum and size from below',
            idea='Each call returns the sum and the number of nodes of its subtree.',
            approach=r"""
**Post-order.** Both children first; then sum and size of the subtree follow by adding. Integer division rounds down.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
""",
            code=r"""
class AverageOfSubtree {
    int count = 0;

public:
    int averageOfSubtree(TreeNode* root) {
        count = 0;
        sumAndSize(root);
        return count;
    }

private:
    std::vector<int> sumAndSize(TreeNode* node) {
        if (node == nullptr) return {0, 0};
        std::vector<int> l = sumAndSize(node->left);
        std::vector<int> r = sumAndSize(node->right);
        int sum = l[0] + r[0] + node->val, size = l[1] + r[1] + 1;
        if (node->val == sum / size) ++count;
        return {sum, size};
    }
};
""",
            trace=r"""
function run(a) {
  const R = A.mkTree(a), H = {}; let c = 0; A.step('Begin with the leaves.', A.tree('tree', R)); const f = n => { if (!n) return [0, 0]; const l = f(n.left), r = f(n.right), s = l[0] + r[0] + n.val, k = l[1] + r[1] + 1, m = Math.floor(s / k), o = m === n.val; if (o) c++; A.step(`Node ${n.val}: ⌊${s} / ${k}⌋ = ${m}${o ? ', equal' : ', different'}.`, A.tree('tree', R, { hl: { ...H, [n.id]: 'cur' } }), A.vars({ sum: s, size: k, count: c })); H[n.id] = o ? 'ok' : 'bad'; return [s, k]; }; f(R); A.step(`${c} node${c === 1 ? '' : 's'}.`, A.tree('tree', R, { hl: H }), A.text('Result', c, 'ok'));
}
A.scenario('Six nodes', '[4,8,5,0,1,null,6]', () => run([4, 8, 5, 0, 1, null, 6]));
A.scenario('Chain', '[1,null,3,null,9]', () => run([1, null, 3, null, 9]));
""",
        ),
    ],
)
