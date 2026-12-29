"""543. Diameter of Binary Tree"""

PROBLEM = dict(
    num=543,
    slug='diameter-of-binary-tree',
    title='Diameter of Binary Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return the **diameter** of a binary tree: the number of edges on the longest path between any two nodes (it need not pass through the root).

**Example**
```
[1,2,3,4,5] → 3   (4 → 2 → 1 → 3 or 5 → 2 → 1 → 3)
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static DiameterOfBinaryTree solution;

TEST(examples) {
    expectEqual(3, solution.diameterOfBinaryTree(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual(1, solution.diameterOfBinaryTree(TreeNode::of({1, 2})));
}

TEST(notThroughRoot) {
    expectEqual(4, solution.diameterOfBinaryTree(TreeNode::of({1, 2, null, 3, 4, 5, null, null, 6})));
}
""",
    versions=[
        dict(
            name='Heights for every node',
            idea='For each node, measure the height of both sides from the beginning.',
            approach=r"""
**Brute force.** The longest path through a node has as many edges as both subtree heights together. Test every node as the highest point. The heights of deep nodes are computed again for each ancestor.

* Time: **O(n · h)** — each node is visited once per ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth, `h` is the height.
""",
            code=r"""
class DiameterOfBinaryTree {
public:
    int diameterOfBinaryTree(TreeNode* root) {
        if (root == nullptr) return 0;
        int through = height(root->left) + height(root->right);
        return std::max(through, std::max(diameterOfBinaryTree(root->left), diameterOfBinaryTree(root->right)));
    }

private:
    int height(TreeNode* node) { return node == nullptr ? 0 : 1 + std::max(height(node->left), height(node->right)); }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let b = 0, w = 0; const h = x => { if (!x) return []; w++; const l = h(x.left), r = h(x.right); return [x.id, ...(l.length >= r.length ? l : r)]; }; A.step('Every node can be the highest point of the path.', A.tree('tree', R)); const f = x => { if (!x) return; const l = h(x.left), r = h(x.right), s = l.length + r.length, n = s > b; b = Math.max(b, s); A.step(`Node ${x.val}: heights ${l.length} and ${r.length}, path length ${s}${n ? ', a new maximum' : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries([...l, ...r].map(i => [i, n ? 'ok' : 'sel'])), [x.id]: 'cur' } }), A.vars({ best: b, 'nodes visited': w })); f(x.left); f(x.right); }; f(R); A.step(`Diameter ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Through the root', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('Not through the root', '[1,2,null,3,4,5,null,null,6]', () => run([1, 2, null, 3, 4, 5, null, null, 6]));
""",
        ),
        dict(
            name='Heights with a running best',
            idea='The longest path through a node is its left height plus its right height; track the maximum while computing heights.',
            approach=r"""
**Post-order heights.** `height(n) = 1 + max(height(left), height(right))`. At each node, `left + right` edges form the longest path
bending there; keep the maximum.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class DiameterOfBinaryTree {
    int best = 0;

public:
    int diameterOfBinaryTree(TreeNode* root) {
        best = 0;
        height(root);
        return best;
    }

private:
    int height(TreeNode* n) {
        if (n == nullptr) return 0;
        int l = height(n->left), r = height(n->right);
        best = std::max(best, l + r);
        return 1 + std::max(l, r);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let best = 0;
  (function h(n) {
    if (!n) return 0;
    const l = h(n.left), r = h(n.right);
    const nb = l + r > best; if (nb) best = l + r;
    hl[n.id] = 'ok';
    A.step(`${n.val}: left height ${l}, right height ${r}. A path bending here has ${l + r} edges.${nb ? ' New best.' : ''}`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }), A.vars({ best }));
    return 1 + Math.max(l, r);
  })(root);
  A.step(`The diameter is ${best} edges.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
