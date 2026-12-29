"""637. Average of Levels in Binary Tree"""

PROBLEM = dict(
    num=637,
    slug='average-of-levels-in-binary-tree',
    title='Average of Levels in Binary Tree',
    diff='Easy',
    topic='Binary Tree BFS',
    spec=r"""
Return the average value of the nodes on each level of a binary tree, from top to bottom. Answers within `10^-5` are accepted.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [3.00000,14.50000,11.00000]
```

**Constraints**
* `1 <= n <= 10^4`; `-2^31 <= Node.val <= 2^31 - 1`
""",
    test=r"""
static AverageOfLevels solution;

TEST(example) { expectEqual({3.0, 14.5, 11.0}, solution.averageOfLevels(TreeNode::of({3, 9, 20, null, null, 15, 7}))); }

TEST(noOverflow) {
    expectEqual({2147483647.0, 2147483647.0},
                solution.averageOfLevels(TreeNode::of({2147483647, 2147483647, 2147483647})));
}
""",
    versions=[
        dict(
            name='Level-order BFS',
            idea='Sum each level during a level-order traversal and divide by its size.',
            approach=r"""
**BFS by levels.** Pop exactly one level at a time, summing values in a `long long` (to avoid overflow), and divide by the level size.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class AverageOfLevels {
public:
    std::vector<double> averageOfLevels(TreeNode* root) {
        std::vector<double> out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            int size = std::ssize(queue);
            long long sum = 0;
            for (int i = 0; i < size; ++i) {
                TreeNode* n = queue.front();
                queue.pop();
                sum += n->val;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.push_back(static_cast<double>(sum) / size);
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {}; let q = [root];
  while (q.length) {
    const sum = q.reduce((s, n) => s + n.val, 0), avg = sum / q.length;
    out.push(+avg.toFixed(2));
    q.forEach(n => (hl[n.id] = 'cur'));
    A.step(`Level ${q.map(n => n.val).join(', ')}: sum ${sum} ÷ ${q.length} = ${avg}.`, A.tree('tree', root, { hl }), A.arr('averages', out, { hl: { [out.length - 1]: 'ok' } }));
    q.forEach(n => (hl[n.id] = 'ok'));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
  A.step(`Averages: [${out}].`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Classic', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
""",
        ),
        dict(
            name='Depth-first search',
            idea='Collect the sum and the count of each level.',
            approach=r"""
**Depth as index.** The nodes of a level are visited at different times, so a sum and a counter are kept per level. The averages are computed at the end. `double` avoids an overflow of the sums.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one entry per level, up to `n`.
""",
            code=r"""
class AverageOfLevels {
public:
    std::vector<double> averageOfLevels(TreeNode* root) {
        std::vector<std::vector<double>> levels;
        visit(root, 0, levels);
        std::vector<double> out;
        for (const std::vector<double>& level : levels) out.push_back(level[0] / level[1]);
        return out;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<std::vector<double>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.push_back(std::vector<double>(2));
        levels[depth][0] += node->val;
        ++levels[depth][1];
        visit(node->left, depth + 1, levels);
        visit(node->right, depth + 1, levels);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = []; A.step('Sum and count per level.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; if (!L[d]) L.push([0, 0]); L[d][0] += x.val; L[d][1]++; A.step(`Add ${x.val} to level ${d}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.grid('sum, count', L, { hl: { [`${d},0`]: 'ok', [`${d},1`]: 'ok' } })); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('Divide each sum by its count.', A.arr('Result', L.map(l => l[0] / l[1])));
}
A.scenario('Three levels', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Left side is deeper', '[4,2,8,1,3]', () => run([4, 2, 8, 1, 3]));
""",
        ),
    ],
)
