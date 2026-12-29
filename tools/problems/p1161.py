"""1161. Maximum Level Sum of a Binary Tree"""

PROBLEM = dict(
    num=1161,
    slug='maximum-level-sum-of-a-binary-tree',
    title='Maximum Level Sum of a Binary Tree',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
The root is level 1, its children level 2, and so on. Return the smallest level whose node values have the maximal sum.

**Example**
```
[1,7,0,7,-8,null,null] → 2,   [989,null,10250,98693,-89388,null,null,null,-32127] → 2
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static MaximumLevelSum solution;

TEST(examples) {
    expectEqual(2, solution.maxLevelSum(TreeNode::of({1, 7, 0, 7, -8, null, null})));
    expectEqual(2, solution.maxLevelSum(TreeNode::of({989, null, 10250, 98693, -89388, null, null, null, -32127})));
}
""",
    versions=[
        dict(
            name='Level-order BFS',
            idea='Sum each level with BFS and keep the smallest level number with the largest sum.',
            approach=r"""
**BFS by levels.** Sum each level; update the answer only on a strictly larger sum, so ties keep the smaller level.

* Time: **O(n)** — each node once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class MaximumLevelSum {
public:
    int maxLevelSum(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        int best = INT_MIN, bestLevel = 0;
        for (int level = 1; !queue.empty(); ++level) {
            int sum = 0;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                sum += n->val;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            if (sum > best) {
                best = sum;
                bestLevel = level;
            }
        }
        return bestLevel;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let q = [root], best = -Infinity, bl = 0;
  for (let lvl = 1; q.length; lvl++) {
    const s = q.reduce((t, n) => t + n.val, 0), nb = s > best; if (nb) { best = s; bl = lvl; }
    q.forEach(n => (hl[n.id] = nb ? 'ok' : 'sel'));
    A.step(`Level ${lvl}: ${q.map(n => n.val).join(' + ')} = ${s}.${nb ? ' New best.' : ''}`, A.tree('tree', root, { hl }), A.vars({ bestSum: best, bestLevel: bl }));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
  A.step(`Level ${bl} has the largest sum (${best}).`, A.text('Result', bl, 'ok'));
}
A.scenario('Classic', '[1,7,0,7,-8,null,null]', () => run([1, 7, 0, 7, -8, null, null]));
""",
        ),
        dict(
            name='Depth-first search',
            idea='Add each node to the sum of its level and compare all sums at the end.',
            approach=r"""
**Sums per level.** Levels grow at different times, so the comparison must wait until all nodes were visited. Only a larger sum replaces the best one, so the first level wins if sums are equal.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one sum per level, up to `n`.
""",
            code=r"""
class MaximumLevelSum {
public:
    int maxLevelSum(TreeNode* root) {
        std::vector<int> sums;
        visit(root, 0, sums);
        int best = 0;
        for (int i = 1; i < std::ssize(sums); ++i)
            if (sums[i] > sums[best]) best = i;
        return best + 1;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<int>& sums) {
        if (node == nullptr) return;
        if (depth == std::ssize(sums)) sums.push_back(0);
        sums[depth] = sums[depth] + node->val;
        visit(node->left, depth + 1, sums);
        visit(node->right, depth + 1, sums);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), S = []; A.step('One sum per level.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; S[d] = (S[d] || 0) + x.val; A.step(`Add ${x.val} to level ${d + 1}: ${S[d]}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.arr('sums', S, { hl: { [d]: 'ok' } })); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); const m = Math.max(...S), i = S.indexOf(m); A.step(`Level ${i + 1} has the largest sum ${m}.`, A.arr('sums', S, { hl: { [i]: 'ok' } }), A.text('Result', i + 1, 'ok'));
}
A.scenario('Second level', '[1,7,0,7,-8]', () => run([1, 7, 0, 7, -8]));
A.scenario('Negative root', '[-5,-1,-2,3]', () => run([-5, -1, -2, 3]));
""",
        ),
    ],
)
