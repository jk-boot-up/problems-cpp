"""662. Maximum Width of Binary Tree"""

PROBLEM = dict(
    num=662,
    slug='maximum-width-of-binary-tree',
    title='Maximum Width of Binary Tree',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
The width of a level is the number of positions between its leftmost and rightmost non-null nodes, counting the null positions in between
as they would appear in a complete tree. Return the maximum width over all levels (it fits in 32 bits).

**Example**
```
[1,3,2,5,3,null,9]               → 4
[1,3,2,5,null,null,9,6,null,7]   → 7
```

**Constraints**
* `1 <= n <= 3000`
""",
    test=r"""
static MaximumWidth solution;

TEST(examples) {
    expectEqual(4, solution.widthOfBinaryTree(TreeNode::of({1, 3, 2, 5, 3, null, 9})));
    expectEqual(7, solution.widthOfBinaryTree(TreeNode::of({1, 3, 2, 5, null, null, 9, 6, null, 7})));
    expectEqual(2, solution.widthOfBinaryTree(TreeNode::of({1, 3, 2, 5})));
}
""",
    versions=[
        dict(
            name='BFS with position indices',
            idea="Number nodes like a heap (left = 2i, right = 2i + 1); a level's width is last index − first index + 1.",
            approach=r"""
**Positions.** BFS with each node's position: children of `p` are `2p` and `2p + 1`. To avoid huge numbers, renumber each level relative to its
first position before expanding. Width = last − first + 1.

* Time: **O(n)** — each node once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class MaximumWidth {
public:
    int widthOfBinaryTree(TreeNode* root) {
        std::queue<std::pair<TreeNode*, long long>> queue;  // node, position in its level
        queue.emplace(root, 0);
        long long best = 0;
        while (!queue.empty()) {
            int size = std::ssize(queue);
            long long first = queue.front().second, last = first;
            for (int i = 0; i < size; ++i) {
                TreeNode* n = queue.front().first;
                long long pos = queue.front().second - first;
                queue.pop();
                last = pos;
                if (n->left != nullptr) queue.emplace(n->left, 2 * pos);
                if (n->right != nullptr) queue.emplace(n->right, 2 * pos + 1);
            }
            best = std::max(best, last + 1);
        }
        return static_cast<int>(best);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr); let q = [[root, 0]], best = 0;
  for (let lvl = 0; q.length; lvl++) {
    const first = q[0][1], last = q[q.length - 1][1], w = last - first + 1; best = Math.max(best, w);
    A.step(`Level ${lvl}: positions ${q.map(([, p]) => p).join(', ')}. Width = ${last} − ${first} + 1 = ${w}. Best ${best}.`, A.tree('tree', root, { hl: Object.fromEntries(q.map(([n]) => [n.id, 'cur'])) }), A.vars({ width: w, best }));
    q = q.flatMap(([n, p]) => [[n.left, 2 * (p - first)], [n.right, 2 * (p - first) + 1]].filter(([c]) => c));
  }
  A.step(`Maximum width: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Gaps count', '[1,3,2,5,null,null,9,6,null,7]', () => run([1, 3, 2, 5, null, null, 9, 6, null, 7]));
""",
        ),
        dict(
            name='First position of each level',
            idea='A depth-first search compares each node with the leftmost node of its level.',
            approach=r"""
**Recursion with positions.** Children of position `p` get `2p` and `2p + 1`. The left child is visited first, so the first node seen on a level is its leftmost one. Subtracting this first position on each level keeps the numbers small.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — recursion depth and one entry per level; up to `n` for a chain.
""",
            code=r"""
class MaximumWidth {
    std::vector<long long> first;
    long long widest = 0;

public:
    int widthOfBinaryTree(TreeNode* root) {
        first = {};
        widest = 0;
        visit(root, 0, 0);
        return static_cast<int>(widest);
    }

private:
    void visit(TreeNode* node, int depth, long long position) {
        if (node == nullptr) return;
        if (depth == std::ssize(first)) first.push_back(position);
        long long offset = position - first[depth];
        widest = std::max(widest, offset + 1);
        visit(node->left, depth + 1, 2 * position);
        visit(node->right, depth + 1, 2 * position + 1);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), F = [], D = {}; let w = 0; A.step('The root has position 0.', A.tree('tree', R)); const f = (x, d, p) => { if (!x) return; const n = d === F.length; if (n) F.push(p); const c = p - F[d] + 1, m = c > w; w = Math.max(w, c); D[x.id] = 'sel'; A.step(`${x.val}: level ${d}, position ${p}${n ? ', the leftmost here' : `, width ${c}`}${m && !n ? '. A new maximum' : ''}.`, A.tree('tree', R, { hl: { ...D, [x.id]: m ? 'ok' : 'cur' } }), A.arr('first position by level', F), A.vars({ widest: w })); f(x.left, d + 1, 2 * p); f(x.right, d + 1, 2 * p + 1); }; f(R, 0, 0); A.step(`Width ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Gaps count', '[1,3,2,5,null,null,9,6,null,7]', () => run([1, 3, 2, 5, null, null, 9, 6, null, 7]));
""",
        ),
    ],
)
