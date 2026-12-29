"""572. Subtree of Another Tree"""

PROBLEM = dict(
    num=572,
    slug='subtree-of-another-tree',
    title='Subtree of Another Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return `true` if `subRoot` appears in `root` as a **subtree**: some node of `root` together with all its descendants is identical to
`subRoot`.

**Example**
```
root = [3,4,5,1,2], subRoot = [4,1,2]                       → true
root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2] → false
```

**Constraints**
* `1 <= n <= 2000`; `1 <= m <= 1000`
""",
    test=r"""
static SubtreeOfAnotherTree solution;

TEST(examples) {
    expectTrue(solution.isSubtree(TreeNode::of({3, 4, 5, 1, 2}), TreeNode::of({4, 1, 2})));
    expectFalse(solution.isSubtree(TreeNode::of({3, 4, 5, 1, 2, null, null, null, null, 0}), TreeNode::of({4, 1, 2})));
}
""",
    versions=[
        dict(
            name='Same-tree check at every node',
            idea='Try every node of root as a starting point and compare the two trees exactly from there.',
            approach=r"""
**Brute-force matching.** For each node of `root`, check `sameTree(node, subRoot)`.

* Time: **O(n·m)** — up to n starting points, each comparing up to m nodes.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class SubtreeOfAnotherTree {
public:
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        if (root == nullptr) return false;
        return same(root, subRoot) || isSubtree(root->left, subRoot) || isSubtree(root->right, subRoot);
    }

private:
    bool same(TreeNode* a, TreeNode* b) {
        if (a == nullptr || b == nullptr) return a == b;
        return a->val == b->val && same(a->left, b->left) && same(a->right, b->right);
    }
};
""",
            trace=r"""
function run(ra, sa) {
  const root = A.mkTree(ra), sub = A.mkTree(sa);
  const same = (a, b) => (!a || !b ? a === b : a.val === b.val && same(a.left, b.left) && same(a.right, b.right));
  const mark = (n, o, c) => { if (!n) return; o[n.id] = c; mark(n.left, o, c); mark(n.right, o, c); };
  const order = []; (function pre(n) { if (!n) return; order.push(n); pre(n.left); pre(n.right); })(root);
  for (const n of order) {
    const ok = same(n, sub), hl = {}; mark(n, hl, ok ? 'ok' : 'sel'); hl[n.id] = ok ? 'ok' : 'cur';
    A.step(`Compare the subtree rooted at ${n.val} with subRoot: ${ok ? 'identical' : 'different'}.`, A.tree('root', root, { hl }), A.tree('subRoot', sub));
    if (ok) { A.step('Found a matching subtree.', A.text('Result', 'true', 'ok')); return; }
  }
  A.step('No node starts an identical subtree.', A.text('Result', 'false', 'bad'));
}
A.scenario('Present', 'root = [3,4,5,1,2], subRoot = [4,1,2]', () => run([3, 4, 5, 1, 2], [4, 1, 2]));
""",
        ),
        dict(
            name='Search in the text of the tree',
            idea='Write both trees as texts and search one inside the other.',
            approach=r"""
**Serialization.** In preorder with markers for empty places, every subtree is a contiguous part of the text. A comma before each value prevents that `2` is found inside `12`. The library search is fast in practice; with a linear method such as KMP, the worst case would be O(n + m).

* Time: **O(n · m)** — worst case of the library search; the texts take O(n + m).
* Space: **O(n + m)** — both texts.
""",
            code=r"""
class SubtreeOfAnotherTree {
public:
    bool isSubtree(TreeNode* root, TreeNode* subRoot) { return text(root).find(text(subRoot)) != std::string::npos; }

private:
    std::string text(TreeNode* root) {
        std::string out;
        write(root, out);
        return out;
    }

    void write(TreeNode* node, std::string& out) {
        if (node == nullptr) {
            out += ",#";
            return;
        }
        out += ',';
        out += std::to_string(node->val);
        write(node->left, out);
        write(node->right, out);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const R = A.mkTree(a), S = A.mkTree(b), W = x => (x ? [String(x.val), ...W(x.left), ...W(x.right)] : ['#']), p = W(R), q = W(S); A.step('Write both trees in preorder, with # for empty places.', A.tree('root', R), A.tree('subRoot', S)); A.step(`The long text has ${p.length} entries.`, A.arr('text of root', p), A.arr('text of subRoot', q)); for (let i = 0; i + q.length <= p.length; i++) { const k = q.findIndex((x, j) => x !== p[i + j]), o = k < 0; A.step(o ? `From ${i}: all entries are equal.` : `From ${i}: ${p[i + k]} instead of ${q[k]}.`, A.arr('text of root', p, { range: [i, i + q.length - 1], hl: o ? Object.fromEntries(q.map((_, j) => [i + j, 'ok'])) : { [i + k]: 'bad' } }), A.arr('text of subRoot', q, { hl: o ? {} : { [k]: 'bad' } })); if (o) { A.step('Contained.', A.text('Result', true, 'ok')); return; } } A.step('Not contained.', A.text('Result', false, 'bad'));
}
A.scenario('Contained', '[4,1,2] in [3,4,5,1,2]', () => run([3, 4, 5, 1, 2], [4, 1, 2]));
A.scenario('One more node below', '[4,1,2] in [3,4,5,1,2,null,null,null,null,0]', () => run([3, 4, 5, 1, 2, null, null, null, null, 0], [4, 1, 2]));
""",
        ),
    ],
)
