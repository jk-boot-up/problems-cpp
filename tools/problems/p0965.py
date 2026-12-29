"""965. Univalued Binary Tree"""

PROBLEM = dict(
    num=965,
    slug='univalued-binary-tree',
    title='Univalued Binary Tree',
    diff='Easy',
    topic='Binary Tree DFS',
    spec=r"""
Return whether all nodes of a binary tree have the same value.

**Example**
```
[1,1,1,1,1,null,1] → true
[2,2,2,5,2]        → false
```

**Constraints**
* `1` to `100` nodes
""",
    test=r"""
static UnivaluedTree solution;

TEST(examples) {
    expectTrue(solution.isUnivalTree(TreeNode::of({1, 1, 1, 1, 1, null, 1})));
    expectFalse(solution.isUnivalTree(TreeNode::of({2, 2, 2, 5, 2})));
    expectTrue(solution.isUnivalTree(TreeNode::of({3})));
}
""",
    versions=[
        dict(
            name='Level by level',
            idea='Go through the tree with a queue.',
            approach=r"""
**Breadth-first search.** A different value near the root is found quickly, and deep trees need no recursion.

* Time: **O(n)** — each node at most once.
* Space: **O(n)** — the queue.
""",
            code=r"""
class UnivaluedTree {
public:
    bool isUnivalTree(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            TreeNode* node = queue.front();
            queue.pop();
            if (node->val != root->val) return false;
            if (node->left != nullptr) queue.push(node->left);
            if (node->right != nullptr) queue.push(node->right);
        }
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const R = A.mkTree(a), q = [R], D = {}; A.step('Begin with the root in the queue.', A.tree('tree', R), A.arr('queue', q.map(n => n.val), { noIdx: true })); while (q.length) { const n = q.shift(), o = n.val === R.val; D[n.id] = o ? 'ok' : 'bad'; if (o) q.push(...[n.left, n.right].filter(Boolean)); A.step(`Take ${n.val}: ${o ? 'equal' : 'different'}.`, A.tree('tree', R, { hl: { ...D } }), A.arr('queue', q.map(x => x.val), { noIdx: true })); if (!o) { A.step('Not univalued.', A.text('Result', false, 'bad')); return; } } A.step('Univalued.', A.text('Result', true, 'ok'));
}
A.scenario('Equal values', '6 nodes', () => run([1, 1, 1, 1, 1, null, 1]));
A.scenario('Another value', '5 nodes', () => run([2, 2, 2, 5, 2]));
""",
        ),
        dict(
            name='Compare with the parent',
            idea='If each child has the value of its parent, all values are equal.',
            approach=r"""
**Recursion.** Pass the value of the root down. An empty subtree is fine; a node with another value ends the search.

* Time: **O(n)** — each node at most once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
""",
            code=r"""
class UnivaluedTree {
public:
    bool isUnivalTree(TreeNode* root) { return all(root, root->val); }

private:
    bool all(TreeNode* node, int value) {
        return node == nullptr || (node->val == value && all(node->left, value) && all(node->right, value));
    }
};
""",
            trace=r"""
function run(a) {
  const R = A.mkTree(a), D = {}; A.step(`Every node must have the value ${R.val}.`, A.tree('tree', R)); const f = n => { if (!n) return true; const o = n.val === R.val; D[n.id] = o ? 'ok' : 'bad'; A.step(`${n.val}: ${o ? 'equal' : 'different'}.`, A.tree('tree', R, { hl: { ...D } }), A.vars({ value: R.val })); return o && f(n.left) && f(n.right); }; const r = f(R); A.step(r ? 'All values are equal.' : 'Stop: there is another value.', A.tree('tree', R, { hl: D })); A.step(r ? 'Univalued.' : 'Not univalued.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Equal values', '6 nodes', () => run([1, 1, 1, 1, 1, null, 1]));
A.scenario('Another value', '5 nodes', () => run([2, 2, 2, 5, 2]));
""",
        ),
    ],
)
