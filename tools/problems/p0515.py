"""515. Find Largest Value in Each Tree Row"""

PROBLEM = dict(
    num=515,
    slug='find-largest-value-in-each-tree-row',
    title='Find Largest Value in Each Tree Row',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
Return the largest value in each row of a binary tree, from top to bottom.

**Example**
```
[1,3,2,5,3,null,9] → [1,3,9]
[1,2,3]            → [1,3]
```

**Constraints**
* `0 <= n <= 10^4`
""",
    test=r"""
static LargestValuePerRow solution;

TEST(examples) {
    expectEqual({1, 3, 9}, solution.largestValues(TreeNode::of({1, 3, 2, 5, 3, null, 9})));
    expectEqual({1, 3}, solution.largestValues(TreeNode::of({1, 2, 3})));
    expectEqual({}, solution.largestValues(nullptr));
    expectEqual({INT_MIN}, solution.largestValues(TreeNode::of({INT_MIN})));
}
""",
    versions=[
        dict(
            name='BFS with a level maximum',
            idea='Level-order traversal, keeping the maximum of each level.',
            approach=r"""
**Level by level.** Process the queue one level at a time (its size at the start of the level) and track the maximum.

* Time: **O(n)** — every node enters the queue once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class LargestValuePerRow {
public:
    std::vector<int> largestValues(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            int best = INT_MIN;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                best = std::max(best, n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.push_back(best);
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = []; let q = [root];
  A.step('Walk the tree one row at a time.', A.tree('tree', root));
  while (q.length) {
    const best = Math.max(...q.map(n => n.val)), hl = {};
    q.forEach(n => (hl[n.id] = n.val === best ? 'ok' : 'cur')); out.push(best);
    A.step(`Row [${q.map(n => n.val)}]: the largest is ${best}.`, A.tree('tree', root, { hl }), A.arr('row maxima', out, { hl: { [out.length - 1]: 'ok' } }));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
  A.step(`Row maxima: [${out}].`, A.arr('row maxima', out));
}
A.scenario('Example', '[1,3,2,5,3,null,9]', () => run([1, 3, 2, 5, 3, null, 9]));
""",
        ),
        dict(
            name='Depth-first search',
            idea='Visit the tree in depth and update the maximum of the current row.',
            approach=r"""
**Depth as index.** The first node of a row adds an entry, every further node can only increase it. The order of the visits does not matter for a maximum.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`, besides the result.
""",
            code=r"""
class LargestValuePerRow {
public:
    std::vector<int> largestValues(TreeNode* root) {
        std::vector<int> largest;
        visit(root, 0, largest);
        return largest;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<int>& largest) {
        if (node == nullptr) return;
        if (depth == std::ssize(largest)) largest.push_back(node->val);
        else largest[depth] = std::max(largest[depth], node->val);
        visit(node->left, depth + 1, largest);
        visit(node->right, depth + 1, largest);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = []; A.step('One maximum per row.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; const w = L[d], n = d === L.length || x.val > w; L[d] = n ? x.val : w; A.step(w === undefined ? `${x.val} is the first value in row ${d}.` : n ? `${x.val} is larger than ${w} in row ${d}.` : `${x.val} is not larger than ${w} in row ${d}.`, A.tree('tree', R, { hl: { [x.id]: n ? 'ok' : 'cur' } }), A.arr('largest', L, { hl: { [d]: n ? 'ok' : 'sel' } })); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('Done.', A.arr('Result', L));
}
A.scenario('Three rows', '[1,3,2,5,3,null,9]', () => run([1, 3, 2, 5, 3, null, 9]));
A.scenario('Maximum on the left', '[4,8,6,1,2]', () => run([4, 8, 6, 1, 2]));
""",
        ),
    ],
)
