"""872. Leaf-Similar Trees"""

PROBLEM = dict(
    num=872,
    slug='leaf-similar-trees',
    title='Leaf-Similar Trees',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Two binary trees are **leaf-similar** if their leaf values, read left to right, form the same sequence. Return whether `root1` and `root2`
are leaf-similar.

**Example**
```
[3,5,1,6,2,9,8,null,null,7,4] and [3,5,1,6,7,4,2,null,null,null,null,null,null,9,8] → true
[1,2,3] and [1,3,2] → false
```

**Constraints**
* `1 <= nodes <= 200`
""",
    test=r"""
static LeafSimilarTrees solution;

TEST(examples) {
    expectTrue(solution.leafSimilar(TreeNode::of({3, 5, 1, 6, 2, 9, 8, null, null, 7, 4}),
                                    TreeNode::of({3, 5, 1, 6, 7, 4, 2, null, null, null, null, null, null, 9, 8})));
    expectFalse(solution.leafSimilar(TreeNode::of({1, 2, 3}), TreeNode::of({1, 3, 2})));
}
""",
    versions=[
        dict(
            name='Collect leaf sequences',
            idea="Collect each tree's leaves left to right and compare the two sequences.",
            approach=r"""
**DFS to the leaves.** A left-first DFS lists leaves in left-to-right order; compare the two lists.

* Time: **O(n + m)** — both trees once.
* Space: **O(n + m)** — the leaf lists and recursion.
""",
            code=r"""
class LeafSimilarTrees {
public:
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        std::vector<int> a;
        std::vector<int> b;
        leaves(root1, a);
        leaves(root2, b);
        return a == b;
    }

private:
    void leaves(TreeNode* n, std::vector<int>& out) {
        if (n == nullptr) return;
        if (n->left == nullptr && n->right == nullptr) out.push_back(n->val);
        leaves(n->left, out);
        leaves(n->right, out);
    }
};
""",
            trace=r"""
function run(x, y) {
  const r1 = A.mkTree(x), r2 = A.mkTree(y);
  const leaves = r => { const out = [], hl = {}; (function d(n) { if (!n) return; if (!n.left && !n.right) { out.push(n.val); hl[n.id] = 'ok'; } d(n.left); d(n.right); })(r); return [out, hl]; };
  const [a, ha] = leaves(r1), [b, hb] = leaves(r2);
  A.step(`Tree 1 leaves, left to right: [${a}].`, A.tree('tree 1', r1, { hl: ha }), A.arr('leaves 1', a));
  A.step(`Tree 2 leaves, left to right: [${b}].`, A.tree('tree 2', r2, { hl: hb }), A.arr('leaves 2', b));
  const ok = a.join() === b.join();
  A.step(ok ? 'The sequences are equal.' : 'The sequences differ.', A.arr('leaves 1', a), A.arr('leaves 2', b), A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Similar', 'two trees with leaves 6,7,4,9,8', () => run([3, 5, 1, 6, 2, 9, 8, null, null, 7, 4], [3, 5, 1, 6, 7, 4, 2, null, null, null, null, null, null, 9, 8]));
""",
        ),
        dict(
            name='Compare leaf by leaf',
            idea='Walk through both trees at the same time and stop at the first difference.',
            approach=r"""
**Two stacks.** Each stack remembers the unfinished part of its tree. `nextLeaf` goes on to the next leaf. No list of leaves is stored, and a difference at the beginning ends the work early.

* Time: **O(n + m)** — each node at most once.
* Space: **O(h)** — the heights of both trees, up to `n + m`.
""",
            code=r"""
class LeafSimilarTrees {
public:
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        std::deque<TreeNode*> a = {root1};
        std::deque<TreeNode*> b = {root2};
        while (!a.empty() && !b.empty())
            if (nextLeaf(a) != nextLeaf(b)) return false;
        return a.empty() && b.empty();
    }

private:
    int nextLeaf(std::deque<TreeNode*>& stack) {
        while (true) {
            TreeNode* node = stack.front();
            stack.pop_front();
            if (node->left == nullptr && node->right == nullptr) return node->val;
            if (node->right != nullptr) stack.push_front(node->right);
            if (node->left != nullptr) stack.push_front(node->left);
        }
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(p, q) {
  const P = A.mkTree(p), Q = A.mkTree(q), a = [P], b = [Q], H = {}, K = {}; const N = s => { for (;;) { const x = s.pop(); if (!x.left && !x.right) return x; if (x.right) s.push(x.right); if (x.left) s.push(x.left); } }; const V = () => [A.tree('root1', P, { hl: H }), A.tree('root2', Q, { hl: K }), A.stack('stack 1', a.map(x => x.val)), A.stack('stack 2', b.map(x => x.val))]; A.step('Both stacks contain the root.', V()); while (a.length && b.length) { const x = N(a), y = N(b), o = x.val === y.val; H[x.id] = K[y.id] = o ? 'ok' : 'bad'; A.step(o ? `Both next leaves are ${x.val}.` : `${x.val} and ${y.val} are different.`, V()); if (!o) { A.step('Not similar.', A.text('Result', false, 'bad')); return; } } const r = !a.length && !b.length; A.step(r ? 'Both trees are finished.' : 'One tree has more leaves.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Similar', 'leaves 6, 7, 4', () => run([3, 5, 4, 6, 7], [3, 6, 1, null, null, 7, 4]));
A.scenario('Different order', 'leaves 2, 3 and 3, 2', () => run([1, 2, 3], [1, 3, 2]));
""",
        ),
    ],
)
