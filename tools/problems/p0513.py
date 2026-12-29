"""513. Find Bottom Left Tree Value"""

PROBLEM = dict(
    num=513,
    slug='find-bottom-left-tree-value',
    title='Find Bottom Left Tree Value',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
Return the leftmost value in the **last** row of a binary tree.

**Example**
```
[2,1,3]                          → 1
[1,2,3,4,null,5,6,null,null,7]   → 7
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static BottomLeftValue solution;

TEST(examples) {
    expectEqual(1, solution.findBottomLeftValue(TreeNode::of({2, 1, 3})));
    expectEqual(7, solution.findBottomLeftValue(TreeNode::of({1, 2, 3, 4, null, 5, 6, null, null, 7})));
    expectEqual(5, solution.findBottomLeftValue(TreeNode::of({5})));
    expectEqual(3, solution.findBottomLeftValue(TreeNode::of({1, null, 2, null, 3})));
}
""",
    versions=[
        dict(
            name='Right-to-left BFS',
            idea='Do a BFS that visits each level right to left; the very last node dequeued is the bottom-left one.',
            approach=r"""
**Reverse BFS.** Enqueue the right child before the left child. Then the last node dequeued is in the deepest level and is its leftmost
node.

* Time: **O(n)** — every node enters the queue once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class BottomLeftValue {
public:
    int findBottomLeftValue(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        TreeNode* node = root;
        while (!queue.empty()) {
            node = queue.front();
            queue.pop();
            if (node->right != nullptr) queue.push(node->right);
            if (node->left != nullptr) queue.push(node->left);
        }
        return node->val;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), q = [root], hl = {}; let last = root;
  A.step('BFS, but push the right child before the left. The last node out is the leftmost node of the deepest row.', A.tree('tree', root), A.arr('queue', [root.val]));
  while (q.length) {
    last = q.shift(); hl[last.id] = 'dim';
    if (last.right) q.push(last.right); if (last.left) q.push(last.left);
    A.step(`Dequeue ${last.val}; enqueue ${[last.right, last.left].filter(Boolean).map(n => n.val).join(' then ') || 'nothing'}.`, A.tree('tree', root, { hl: { ...hl, [last.id]: 'cur' } }), A.arr('queue', q.map(n => n.val)));
  }
  A.step(`The last node dequeued is ${last.val}.`, A.tree('tree', root, { hl: { [last.id]: 'ok' } }), A.text('Result', last.val, 'ok'));
}
A.scenario('Deep left', '[1,2,3,4,null,5,6,null,null,7]', () => run([1, 2, 3, 4, null, 5, 6, null, null, 7]));
""",
        ),
        dict(
            name='Depth-first search',
            idea='The first node on a new depth is the leftmost one.',
            approach=r"""
**Left side first.** The search always visits the left child before the right one. So the first node that is deeper than all before it is the leftmost of its row. The last such node is the result.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class BottomLeftValue {
    int deepest = 0;
    int value = 0;

public:
    int findBottomLeftValue(TreeNode* root) {
        deepest = 0;
        visit(root, 1);
        return value;
    }

private:
    void visit(TreeNode* node, int depth) {
        if (node == nullptr) return;
        if (depth > deepest) {
            deepest = depth;
            value = node->val;
        }
        visit(node->left, depth + 1);
        visit(node->right, depth + 1);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let d = 0, v = null; A.step('Visit the left side first.', A.tree('tree', R)); const f = (x, k) => { if (!x) return; const n = k > d; if (n) { d = k; v = x; } A.step(n ? `${x.val} is the first node on depth ${k}.` : `${x.val} is on depth ${k}, which is already known.`, A.tree('tree', R, { hl: { [v.id]: 'ok', ...(n ? {} : { [x.id]: 'cur' }) } }), A.vars({ deepest: d, value: v.val })); f(x.left, k + 1); f(x.right, k + 1); }; f(R, 1); A.step(`${v.val}.`, A.text('Result', v.val, 'ok'));
}
A.scenario('Deep on the right', '[1,2,3,4,null,5,6,null,null,7]', () => run([1, 2, 3, 4, null, 5, 6, null, null, 7]));
A.scenario('Two levels', '[2,1,3]', () => run([2, 1, 3]));
""",
        ),
    ],
)
