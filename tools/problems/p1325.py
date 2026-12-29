"""1325. Delete Leaves With a Given Value"""

PROBLEM = dict(
    num=1325,
    slug='delete-leaves-with-a-given-value',
    title='Delete Leaves With a Given Value',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Delete every leaf whose value is `target`. If deleting leaves turns a parent into a target-valued leaf, delete it too, and so on.

**Example**
```
[1,2,3,2,null,2,4], target = 2 → [1,null,3,null,4]
[1,3,3,3,2],        target = 3 → [1,3,null,null,2]
[1,2,null,2,null,2], target = 2 → [1]
```

**Constraints**
* `1 <= n <= 3000`
""",
    test=r"""
static DeleteLeavesWithValue solution;

TEST(examples) {
    expectEqual({1, std::nullopt, 3, std::nullopt, 4},
                TreeNode::toList(solution.removeLeafNodes(TreeNode::of({1, 2, 3, 2, null, 2, 4}), 2)));
    expectEqual({1, 3, std::nullopt, std::nullopt, 2},
                TreeNode::toList(solution.removeLeafNodes(TreeNode::of({1, 3, 3, 3, 2}), 3)));
    expectEqual({1}, TreeNode::toList(solution.removeLeafNodes(TreeNode::of({1, 2, null, 2, null, 2}), 2)));
    expectTrue(solution.removeLeafNodes(TreeNode::of({1, 1, 1}), 1) == nullptr);
}
""",
    versions=[
        dict(
            name='Repeat until nothing changes',
            idea='Remove all matching leaves of the current tree and begin again.',
            approach=r"""
**Direct translation.** A pass looks at a node before its children, so a node that becomes a leaf by a deletion is found in the next pass only. Looking at the children first needs a single pass.

* Time: **O(n · h)** — one pass per level in the worst case; O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class DeleteLeavesWithValue {
    bool changed = false;

public:
    TreeNode* removeLeafNodes(TreeNode* root, int target) {
        do {
            changed = false;
            root = pass(root, target);
        } while (changed);
        return root;
    }

private:
    TreeNode* pass(TreeNode* node, int target) {
        if (node == nullptr) return nullptr;
        if (node->left == nullptr && node->right == nullptr && node->val == target) {
            changed = true;
            return nullptr;
        }
        node->left = pass(node->left, target);
        node->right = pass(node->right, target);
        return node;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V, t) {
  let R = A.mkTree(V), p = 0; A.step(`Remove the leaves with the value ${t}.`, A.tree('tree', R)); for (;;) { p++; const L = []; const f = x => { if (!x) return; if (!x.left && !x.right && x.val === t) L.push(x); f(x.left); f(x.right); }; f(R); A.step(L.length ? `Pass ${p}: ${L.length} matching ${L.length > 1 ? 'leaves' : 'leaf'}.` : `Pass ${p}: no matching leaf.`, A.tree('tree', R, { hl: Object.fromEntries(L.map(x => [x.id, 'bad'])) })); if (!L.length) break; const c = x => { if (!x || L.includes(x)) return null; x.left = c(x.left); x.right = c(x.right); return x; }; R = c(R); if (!R) { A.step('The whole tree is removed.', A.text('Result', 'null', 'bad')); return; } A.step('Remove them.', A.tree('tree', R)); } A.step('Done.', A.tree('Result', R));
}
A.scenario('New leaves arise', '[1,2,3,2,null,2,4], target 2', () => run([1, 2, 3, 2, null, 2, 4], 2));
A.scenario('Chain', '[1,2,null,2,null,2], target 2', () => run([1, 2, null, 2, null, 2], 2));
""",
        ),
        dict(
            name='Post-order pruning',
            idea='Clean the children first; a node that becomes a leaf with the target value is then removed too.',
            approach=r"""
**Bottom-up.** Recurse into both children first and replace them with the pruned results. Only then check the node itself: if it has no
children left and its value is `target`, return `nullptr`.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class DeleteLeavesWithValue {
public:
    TreeNode* removeLeafNodes(TreeNode* root, int target) {
        if (root == nullptr) return nullptr;
        root->left = removeLeafNodes(root->left, target);
        root->right = removeLeafNodes(root->right, target);
        return root->left == nullptr && root->right == nullptr && root->val == target ? nullptr : root;
    }
};
""",
            trace=r"""
function run(arr, target) {
  const root = A.mkTree(arr), hl = {};
  A.step(`Remove leaves with value ${target}, children first, so parents that become such leaves go too.`, A.tree('tree', root));
  const out = (function go(n) {
    if (!n) return null;
    n.left = go(n.left); n.right = go(n.right);
    if (!n.left && !n.right && n.val === target) { A.step(`${n.val} is now a leaf with the target value: delete it.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'bad' } })); return null; }
    hl[n.id] = 'ok';
    A.step(`${n.val} stays${n.left || n.right ? ' (it still has children)' : ` (its value is not ${target})`}.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }));
    return n;
  })(root);
  A.step(out ? 'Pruning complete.' : 'The whole tree was deleted.', out ? A.tree('result', out, { hl }) : A.text('Result', 'null', 'bad'));
}
A.scenario('Cascade', '[1,2,3,2,null,2,4], target 2', () => run([1, 2, 3, 2, null, 2, 4], 2));
""",
        ),
    ],
)
