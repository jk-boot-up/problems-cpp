"""958. Check Completeness of a Binary Tree"""

PROBLEM = dict(
    num=958,
    slug='check-completeness-of-a-binary-tree',
    title='Check Completeness of a Binary Tree',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
In a complete binary tree, every level except possibly the last is full, and the last one is filled from the left. Return whether the tree is complete.

**Example**
```
[1,2,3,4,5,6]      → true
[1,2,3,4,5,null,7] → false
```

**Constraints**
* `1 <= number of nodes <= 100`
""",
    test=r"""
static CompleteTree solution;

TEST(examples) {
    expectTrue(solution.isCompleteTree(TreeNode::of({1, 2, 3, 4, 5, 6})));
    expectFalse(solution.isCompleteTree(TreeNode::of({1, 2, 3, 4, 5, null, 7})));
    expectTrue(solution.isCompleteTree(TreeNode::of({1})));
    expectFalse(solution.isCompleteTree(TreeNode::of({1, null, 2})));
    expectFalse(solution.isCompleteTree(TreeNode::of({1, 2, 3, null, null, 4, 5})));
}
""",
    versions=[
        dict(
            name='Number the places',
            idea='Give each node its place number; in a complete tree, the largest equals the number of nodes.',
            approach=r"""
**Numbers as in a heap.** The root is 1, the children of `i` are `2i` and `2i + 1`. A number above the node count shows that a place before it is empty. Stopping there also keeps the numbers small.

* Time: **O(n)** — each node at most once.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class CompleteTree {
public:
    bool isCompleteTree(TreeNode* root) { return fits(root, 1, size(root)); }

private:
    bool fits(TreeNode* node, int place, int size) {
        if (node == nullptr) return true;
        return place <= size && fits(node->left, 2 * place, size) && fits(node->right, 2 * place + 1, size);
    }

    int size(TreeNode* node) { return node == nullptr ? 0 : 1 + size(node->left) + size(node->right); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const R = A.mkTree(a), n = a.filter(x => x !== null).length, H = {}, P = []; A.step(`${n} nodes: the places 1 to ${n} must be used.`, A.tree('tree', R)); const f = (t, p) => { if (!t) return true; const o = p <= n; H[t.id] = o ? 'ok' : 'bad'; P.push(`${t.val}: ${p}`); A.step(`Node ${t.val} has place ${p}${o ? '' : `, above ${n}`}.`, A.tree('tree', R, { hl: H }), A.arr('node: place', P, { noIdx: true })); return o && f(t.left, 2 * p) && f(t.right, 2 * p + 1); }; const r = f(R, 1); A.step(r ? 'Complete.' : 'Some place before it is empty.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Complete', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Gap before a node', '[1,2,3,4,5,null,7]', () => run([1, 2, 3, 4, 5, null, 7]));
""",
        ),
        dict(
            name='No node after a gap',
            idea='Read the tree level by level, including empty places; after the first gap, nothing may follow.',
            approach=r"""
**Breadth-first with nulls.** Put missing children into the queue as well. When the first `nullptr` comes out, all remaining entries must be `nullptr` too.

* Time: **O(n)** — each node and each gap once.
* Space: **O(n)** — the queue.
""",
            code=r"""
class CompleteTree {
public:
    bool isCompleteTree(TreeNode* root) {
        std::deque<TreeNode*> queue;  // allows null
        queue.push_back(root);
        while (queue.front() != nullptr) {
            TreeNode* node = queue.front();
            queue.pop_front();
            queue.push_back(node->left);
            queue.push_back(node->right);
        }
        for (TreeNode* node : queue)
            if (node != nullptr) return false;
        return true;
    }
};
""",
            trace=r"""
function run(a) {
  const R = A.mkTree(a), q = [R], H = {}; const V = h => [A.tree('tree', R, { hl: { ...H, ...h } }), A.arr('queue', q.map(n => (n ? n.val : '∅')), { noIdx: true, hl: { 0: 'cur' } })]; A.step('Read the tree level by level.', V({})); while (q[0]) { const n = q.shift(); q.push(n.left, n.right); H[n.id] = 'sel'; A.step(`Take ${n.val}, add its ${n.left && n.right ? 'children' : 'children or gaps'}.`, V({ [n.id]: 'cur' })); } const x = q.filter(Boolean); A.step(`The first gap: ${x.length ? `${x.map(n => n.val).join(', ')} still follow${x.length === 1 ? 's' : ''}` : 'only gaps follow'}.`, V(Object.fromEntries(x.map(n => [n.id, 'bad'])))); A.step(x.length ? 'Not complete.' : 'Complete.', A.text('Result', !x.length, x.length ? 'bad' : 'ok'));
}
A.scenario('Complete', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Gap before a node', '[1,2,3,4,5,null,7]', () => run([1, 2, 3, 4, 5, null, 7]));
""",
        ),
    ],
)
