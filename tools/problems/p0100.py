"""100. Same Tree"""

PROBLEM = dict(
    num=100,
    slug='same-tree',
    title='Same Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Given the roots `p` and `q` of two binary trees, return `true` if they are structurally identical with equal values in every node.

**Example 1**
```
Input:  p = [1,2,3], q = [1,2,3]
Output: true
```

**Example 2**
```
Input:  p = [1,2], q = [1,null,2]
Output: false
```

**Constraints**
* `0 <= n <= 100`; `-10^4 <= Node.val <= 10^4`
""",
    test=r"""
static SameTree solution;

TEST(same) { expectTrue(solution.isSameTree(TreeNode::of({1, 2, 3}), TreeNode::of({1, 2, 3}))); }

TEST(differentShape) { expectFalse(solution.isSameTree(TreeNode::of({1, 2}), TreeNode::of({1, null, 2}))); }

TEST(differentValues) { expectFalse(solution.isSameTree(TreeNode::of({1, 2, 1}), TreeNode::of({1, 1, 2}))); }
""",
    versions=[
        dict(
            name='Queue of pairs',
            idea='Compare the nodes level by level without recursion.',
            approach=r"""
**Breadth-first search.** The queue holds pairs of places that must be equal. Two empty places are fine; one empty place or different values end the comparison. The children are added in the same order for both trees.

* Time: **O(n)** — each pair is compared once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class SameTree {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        std::queue<TreeNode*> queue;
        queue.push(p);
        queue.push(q);
        while (!queue.empty()) {
            TreeNode* a = queue.front();
            queue.pop();
            TreeNode* b = queue.front();
            queue.pop();
            if (a == nullptr && b == nullptr) continue;
            if (a == nullptr || b == nullptr || a->val != b->val) return false;
            queue.push(a->left);
            queue.push(b->left);
            queue.push(a->right);
            queue.push(b->right);
        }
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(x, y) {
  const P = A.mkTree(x), Q = A.mkTree(y), q = [[P, Q]]; const V = (a, b, c) => [A.tree('p', P, { hl: a ? { [a.id]: c } : {} }), A.tree('q', Q, { hl: b ? { [b.id]: c } : {} }), A.arr('queue', q.map(([m, n]) => `${m ? m.val : 'empty'} and ${n ? n.val : 'empty'}`), { noIdx: true })]; A.step('Begin with both roots.', V(null, null, 'cur')); while (q.length) { const [a, b] = q.shift(); if (!a && !b) { A.step('Two empty places: equal.', V(null, null, 'cur')); continue; } if (!a || !b || a.val !== b.val) { A.step(`${a ? a.val : 'Empty'} and ${b ? b.val : 'empty'} differ.`, V(a, b, 'bad')); A.step('Different trees.', A.text('Result', false, 'bad')); return; } q.push([a.left, b.left], [a.right, b.right]); A.step(`${a.val} and ${b.val} are equal: add their children.`, V(a, b, 'ok')); } A.step('All pairs are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Equal trees', '[1,2,3] twice', () => run([1, 2, 3], [1, 2, 3]));
A.scenario('Mirrored shape', '[1,2] and [1,null,2]', () => run([1, 2], [1, null, 2]));
""",
        ),
        dict(
            name='Recursive comparison',
            idea='Two trees are the same when their roots match and both pairs of subtrees are the same.',
            approach=r"""
**Recursion.** Both null → same. One null, or values differ → different. Otherwise compare the left pair and the right pair.

* Time: **O(n)** — each node pair is compared once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class SameTree {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        if (p == nullptr || q == nullptr) return p == q;
        return p->val == q->val && isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
    }
};
""",
            trace=r"""
function run(pa, qa) {
  const p = A.mkTree(pa), q = A.mkTree(qa), hp = {}, hq = {};
  const view = () => [A.tree('p', p, { hl: hp }), A.tree('q', q, { hl: hq })];
  A.step('Compare the trees node by node, walking both in the same order.', ...view());
  function same(a, b) {
    if (!a || !b) {
      const ok = a === b;
      if (!ok) { if (a) hp[a.id] = 'bad'; if (b) hq[b.id] = 'bad'; A.step(`One side has node ${(a || b).val}, the other is empty. Different.`, ...view()); }
      return ok;
    }
    hp[a.id] = hq[b.id] = 'cur';
    if (a.val !== b.val) { hp[a.id] = hq[b.id] = 'bad'; A.step(`${a.val} differs from ${b.val}. Different.`, ...view()); return false; }
    A.step(`Both nodes hold ${a.val}. Now compare their children.`, ...view());
    hp[a.id] = hq[b.id] = 'ok';
    return same(a.left, b.left) && same(a.right, b.right);
  }
  const r = same(p, q);
  A.step(r ? 'Every node matched. The trees are the same.' : 'A mismatch was found. The trees differ.', ...view(), A.text('Result', String(r), r ? 'ok' : 'bad'));
}
A.scenario('Same', 'p = [1,2,3], q = [1,2,3]', () => run([1, 2, 3], [1, 2, 3]));
A.scenario('Mirrored shape', 'p = [1,2], q = [1,null,2]', () => run([1, 2], [1, null, 2]));
""",
        ),
    ],
)
