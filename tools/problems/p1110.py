"""1110. Delete Nodes And Return Forest"""

PROBLEM = dict(
    num=1110,
    slug='delete-nodes-and-return-forest',
    title='Delete Nodes And Return Forest',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Delete every node whose value is in `to_delete`. The remaining nodes form a forest; return the roots of its trees, in any order.

**Example**
```
root = [1,2,3,4,5,6,7], to_delete = [3,5] → [[1,2,null,4],[6],[7]]
root = [1,2,4,null,3],  to_delete = [3]   → [[1,2,4]]
```

**Constraints**
* `1 <= n <= 1000`, distinct values
""",
    test=r"""
static DeleteNodesForest solution;

/** The trees of the forest in level-order notation. */
static std::set<std::vector<std::optional<int>>> shapes(const std::vector<TreeNode*>& roots) {
    std::set<std::vector<std::optional<int>>> out;
    for (TreeNode* root : roots) out.insert(TreeNode::toList(root));
    return out;
}

TEST(examples) {
    expectEqual({{1, 2, null, 4}, {6}, {7}}, shapes(solution.delNodes(TreeNode::of({1, 2, 3, 4, 5, 6, 7}), {3, 5})));
    expectEqual({{1, 2, 4}}, shapes(solution.delNodes(TreeNode::of({1, 2, 4, null, 3}), {3})));
    expectEqual({{2}, {3}}, shapes(solution.delNodes(TreeNode::of({1, 2, 3}), {1})));
}
""",
    versions=[
        dict(
            name='Post-order with a delete set',
            idea='Post-order: when a node is deleted, its surviving children become new roots.',
            approach=r"""
**Children first.** Put `to_delete` in a `MyHashSet`. Recurse with a flag saying whether the node's parent was deleted (or it is the root).
A kept node with that flag set is a new root. Process children before deciding, and return `nullptr` for a deleted node so its parent
unlinks it.

* Time: **O(n + d)** — every node is visited once, plus `d` values for the set.
* Space: **O(h + d)** — recursion and the set.
""",
            code=r"""
class DeleteNodesForest {
public:
    std::vector<TreeNode*> delNodes(TreeNode* root, const std::vector<int>& toDelete) {
        MyHashSet<int> del;
        for (int v : toDelete) del.insert(v);
        std::vector<TreeNode*> roots;
        walk(root, true, del, roots);
        return roots;
    }

private:
    TreeNode* walk(TreeNode* node, bool parentGone, const MyHashSet<int>& del, std::vector<TreeNode*>& roots) {
        if (node == nullptr) return nullptr;
        bool gone = del.contains(node->val);
        if (parentGone && !gone) roots.push_back(node);
        node->left = walk(node->left, gone, del, roots);
        node->right = walk(node->right, gone, del, roots);
        return gone ? nullptr : node;
    }
};
""",
            trace=r"""
function run(arr, del) {
  const root = A.mkTree(arr), D = new Set(del), roots = [], hl = {};
  A.step(`Delete ${del.join(', ')}. A kept node whose parent is deleted (or the root) starts a new tree.`, A.tree('tree', root));
  (function mark(n) { if (!n) return; if (D.has(n.val)) hl[n.id] = 'bad'; mark(n.left); mark(n.right); })(root);
  A.step('Nodes to delete are red.', A.tree('tree', root, { hl }));
  (function walk(n, parentGone) {
    if (!n) return null;
    const gone = D.has(n.val);
    if (parentGone && !gone) { roots.push(n.val); hl[n.id] = 'ok'; A.step(`${n.val} stays and has no parent left: it is a new root.`, A.tree('tree', root, { hl }), A.arr('roots', roots, { hl: { [roots.length - 1]: 'ok' } })); }
    n.left = walk(n.left, gone); n.right = walk(n.right, gone);
    return gone ? null : n;
  })(root, true);
  A.step(`The forest has ${roots.length} tree${roots.length === 1 ? '' : 's'}, rooted at ${roots.join(', ')}.`, A.arr('roots', roots));
}
A.scenario('Example', '[1,2,3,4,5,6,7], delete 3 and 5', () => run([1, 2, 3, 4, 5, 6, 7], [3, 5]));
""",
        ),
        dict(
            name='Level by level',
            idea='Cut the links to deleted children and collect the new roots.',
            approach=r"""
**Breadth-first search.** Each node decides about its children. A child to be deleted loses its link. A child that stays becomes a root if its parent is deleted. Every child enters the queue, also a deleted one, because its own children must be checked.

* Time: **O(n + d)** — `n` nodes and `d` values to delete.
* Space: **O(n + d)** — queue and set.
""",
            code=r"""
class DeleteNodesForest {
public:
    std::vector<TreeNode*> delNodes(TreeNode* root, const std::vector<int>& toDelete) {
        MyHashSet<int> deleted;
        for (int x : toDelete) deleted.insert(x);
        std::vector<TreeNode*> roots;
        if (!deleted.contains(root->val)) roots.push_back(root);
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            TreeNode* node = queue.front();
            queue.pop();
            for (TreeNode* child : std::vector<TreeNode*>{node->left, node->right}) {
                if (child == nullptr) continue;
                queue.push(child);
                if (deleted.contains(child->val)) {
                    if (child == node->left) node->left = nullptr;
                    else node->right = nullptr;
                } else if (deleted.contains(node->val)) {
                    roots.push_back(child);
                }
            }
        }
        return roots;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V, D) {
  const R = A.mkTree(V), F = new Set(D), O = F.has(R.val) ? [] : [R], Q = [R]; const B = {}, P = []; const W = h => [A.tree('tree', R, { hl: { ...B, ...h } }), A.arr('queue', Q.map(x => x.val), { noIdx: true }), A.arr('roots', O.map(x => x.val), { noIdx: true })]; const all = x => { if (!x) return; if (F.has(x.val)) B[x.id] = 'bad'; all(x.left); all(x.right); }; all(R); A.step(`Delete ${D.join(' and ')}.`, W({})); while (Q.length) { const x = Q.shift(), T = []; for (const k of ['left', 'right']) { const c = x[k]; if (!c) continue; Q.push(c); if (F.has(c.val)) { P.push([x, k]); T.push(`cut the link to ${c.val}`); } else if (F.has(x.val)) { O.push(c); T.push(`${c.val} becomes a root`); } } A.step(`${x.val}: ${T.join(', ') || 'nothing to do'}.`, W({ [x.id]: 'cur' })); } P.forEach(([x, k]) => (x[k] = null)); A.step(`${O.length} tree${O.length === 1 ? '' : 's'}.`, O.map(x => A.tree(`root ${x.val}`, x)));
}
A.scenario('Delete two nodes', '[1,2,3,4,5,6,7], delete 3 and 5', () => run([1, 2, 3, 4, 5, 6, 7], [3, 5]));
A.scenario('Delete the root', '[1,2,3], delete 1', () => run([1, 2, 3], [1]));
""",
        ),
    ],
)
