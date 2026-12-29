"""1609. Even Odd Tree"""

PROBLEM = dict(
    num=1609,
    slug='even-odd-tree',
    title='Even Odd Tree',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
A tree is **Even-Odd** if, with the root at level 0:

* on even levels, all values are **odd** and strictly increasing left to right;
* on odd levels, all values are **even** and strictly decreasing left to right.

Return whether the tree is Even-Odd.

**Example**
```
[1,10,4,3,null,7,9,12,8,6,null,null,2] → true
[5,4,2,3,3,7]                           → false
[5,9,1,3,5,7]                           → false
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static EvenOddTree solution;

TEST(examples) {
    expectTrue(solution.isEvenOddTree(TreeNode::of({1, 10, 4, 3, null, 7, 9, 12, 8, 6, null, null, 2})));
    expectFalse(solution.isEvenOddTree(TreeNode::of({5, 4, 2, 3, 3, 7})));
    expectFalse(solution.isEvenOddTree(TreeNode::of({5, 9, 1, 3, 5, 7})));
    expectTrue(solution.isEvenOddTree(TreeNode::of({1})));
    expectTrue(solution.isEvenOddTree(TreeNode::of({11, 8, 6, 1, 3, 9, 11, 30, 20, 18, 16, 12, 10, 4, 2, 17})));
}
""",
    versions=[
        dict(
            name='Level-order checks',
            idea='Check each level during a BFS: parity of every value and strict direction of the sequence.',
            approach=r"""
**BFS per level.** Walk each level left to right, remembering the previous value. On even levels require `val` odd and `val > prev`; on odd
levels require `val` even and `val < prev`. Fail fast on the first violation.

* Time: **O(n)** — every node enters the queue once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class EvenOddTree {
public:
    bool isEvenOddTree(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        for (int level = 0; !queue.empty(); ++level) {
            bool even = level % 2 == 0;
            long long prev = even ? LLONG_MIN : LLONG_MAX;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (even && (n->val % 2 == 0 || n->val <= prev)) return false;
                if (!even && (n->val % 2 == 1 || n->val >= prev)) return false;
                prev = n->val;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return true;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let q = [root];
  A.step('Even levels: odd values, strictly increasing. Odd levels: even values, strictly decreasing.', A.tree('tree', root));
  for (let level = 0; q.length; level++) {
    const even = level % 2 === 0; let prev = even ? -Infinity : Infinity;
    for (const n of q) {
      const okParity = even ? n.val % 2 === 1 : n.val % 2 === 0, okOrder = even ? n.val > prev : n.val < prev;
      if (!okParity || !okOrder) { hl[n.id] = 'bad'; A.step(`Level ${level}: ${n.val} ${!okParity ? `should be ${even ? 'odd' : 'even'}` : `should be ${even ? 'greater' : 'smaller'} than ${prev}`}.`, A.tree('tree', root, { hl }), A.text('Result', 'false', 'bad')); return; }
      hl[n.id] = 'ok'; prev = n.val;
    }
    A.step(`Level ${level} [${q.map(n => n.val)}]: all ${even ? 'odd and increasing' : 'even and decreasing'}.`, A.tree('tree', root, { hl }));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
  A.step('Every level passes.', A.text('Result', 'true', 'ok'));
}
A.scenario('Valid', '[1,10,4,3,null,7,9,12,8,6,null,null,2]', () => run([1, 10, 4, 3, null, 7, 9, 12, 8, 6, null, null, 2]));
A.scenario('Bad order', '[5,4,2,3,3,7]', () => run([5, 4, 2, 3, 3, 7]));
""",
        ),
        dict(
            name='Depth-first search',
            idea='Remember the last value of each level.',
            approach=r"""
**One neighbour is enough.** The left side is visited first, so the nodes of each level come from left to right, although the levels alternate. A new node is compared with the last value of its level. A wrong node ends the search.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one value per level, up to `n`.
""",
            code=r"""
class EvenOddTree {
public:
    bool isEvenOddTree(TreeNode* root) {
        std::vector<int> last;
        return fits(root, 0, last);
    }

private:
    bool fits(TreeNode* node, int depth, std::vector<int>& last) {
        if (node == nullptr) return true;
        bool even = depth % 2 == 0;
        if (even == (node->val % 2 == 0)) return false;
        if (depth == std::ssize(last)) {
            last.push_back(node->val);
        } else {
            if (even ? node->val <= last[depth] : node->val >= last[depth]) return false;
            last[depth] = node->val;
        }
        return fits(node->left, depth + 1, last) && fits(node->right, depth + 1, last);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = [], D = {}; A.step('Even levels: odd, increasing values. Odd levels: even, decreasing values.', A.tree('tree', R)); const f = (x, d) => { if (!x) return true; const e = d % 2 === 0, w = L[d], p = (x.val % 2 === 0) === e; let m = `the first value on level ${d}`, o = true; if (p) { o = false; m = `the value must be ${e ? 'odd' : 'even'} on level ${d}`; } else if (w !== undefined) { o = e ? x.val > w : x.val < w; m = `${o ? '' : 'not '}${e ? 'larger' : 'smaller'} than ${w} on level ${d}`; } if (o) L[d] = x.val; D[x.id] = o ? 'ok' : 'bad'; A.step(`${x.val}: ${m}.`, A.tree('tree', R, { hl: D }), A.arr('last value per level', L)); return o && f(x.left, d + 1) && f(x.right, d + 1); }, r = f(R, 0); A.step(r ? 'All nodes fit.' : 'The rule is broken.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Valid', '[1,10,4,3,null,7,9]', () => run([1, 10, 4, 3, null, 7, 9]));
A.scenario('Wrong order', '[5,4,2,3,3,7]', () => run([5, 4, 2, 3, 3, 7]));
""",
        ),
    ],
)
