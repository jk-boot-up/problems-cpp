"""99. Recover Binary Search Tree"""

PROBLEM = dict(
    num=99,
    slug='recover-binary-search-tree',
    title='Recover Binary Search Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Exactly two nodes of a BST had their values swapped by mistake. Recover the tree **without changing its structure**.

**Example**
```
[1,3,null,null,2] → [3,1,null,null,2]
[3,1,4,null,null,2] → [2,1,4,null,null,3]
```

**Constraints**
* `2 <= n <= 1000`
""",
    test=r"""
static RecoverBST solution;

TEST(examples) {
    TreeNode* a = TreeNode::of({1, 3, null, null, 2});
    solution.recoverTree(a);
    expectEqual({3, 1, std::nullopt, std::nullopt, 2}, TreeNode::toList(a));
    TreeNode* b = TreeNode::of({3, 1, 4, null, null, 2});
    solution.recoverTree(b);
    expectEqual({2, 1, 4, std::nullopt, std::nullopt, 3}, TreeNode::toList(b));
}
""",
    versions=[
        dict(
            name='Sort the values',
            idea='Collect all nodes in order and write the sorted values back.',
            approach=r"""
**Two lists.** An in-order walk of a correct search tree returns sorted values. So sort the collected values and assign them to the nodes in the same order. Only two nodes really change.

* Time: **O(n log n)** — sorting; the walk takes O(n).
* Space: **O(n)** — nodes and values.
""",
            code=r"""
class RecoverBST {
public:
    void recoverTree(TreeNode* root) {
        std::vector<TreeNode*> nodes;
        collect(root, nodes);
        std::vector<int> values;
        for (TreeNode* node : nodes) values.push_back(node->val);
        std::sort(values.begin(), values.end());
        for (int i = 0; i < std::ssize(values); ++i) nodes[i]->val = values[i];
    }

private:
    void collect(TreeNode* node, std::vector<TreeNode*>& nodes) {
        if (node == nullptr) return;
        collect(node->left, nodes);
        nodes.push_back(node);
        collect(node->right, nodes);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), N = []; A.step('Two values are at the wrong place.', A.tree('tree', R)); const f = x => { if (!x) return; f(x.left); N.push(x); A.step(`Collect ${x.val}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.arr('values in order', N.map(n => n.val))); f(x.right); }; f(R); const S = N.map(n => n.val).sort((a, b) => a - b), D = N.map((_, i) => i).filter(i => N[i].val !== S[i]); A.step('Sort the values.', A.arr('values in order', N.map(n => n.val), { hl: Object.fromEntries(D.map(i => [i, 'bad'])) }), A.arr('sorted', S, { hl: Object.fromEntries(D.map(i => [i, 'ok'])) })); N.forEach((n, i) => (n.val = S[i])); A.step('Write them back.', A.tree('Result', R, { hl: Object.fromEntries(D.map(i => [N[i].id, 'ok'])) }));
}
A.scenario('Far apart', '[3,1,4,null,null,2]', () => run([3, 1, 4, null, null, 2]));
A.scenario('Parent and grandchild', '[1,3,null,null,2]', () => run([1, 3, null, null, 2]));
""",
        ),
        dict(
            name='In-order scan for inversions',
            idea="In-order order of a BST is sorted; the two swapped nodes show up as the first and last 'descents'.",
            approach=r"""
**Find the inversions.** During an in-order traversal, a node smaller than its predecessor is a descent. The first swapped node is the
predecessor of the first descent; the second is the current node of the last descent (adjacent swaps give a single descent). Swap their
values back.

* Time: **O(n)** — one traversal.
* Space: **O(h)** — the traversal stack.
""",
            code=r"""
class RecoverBST {
public:
    void recoverTree(TreeNode* root) {
        TreeNode* first = nullptr;
        TreeNode* second = nullptr;
        TreeNode* prev = nullptr;
        TreeNode* cur = root;
        std::stack<TreeNode*> stack;
        while (cur != nullptr || !stack.empty()) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            if (prev != nullptr && cur->val < prev->val) {
                if (first == nullptr) first = prev;
                second = cur;
            }
            prev = cur;
            cur = cur->right;
        }
        int t = first->val;
        first->val = second->val;
        second->val = t;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), seq = [], nodes = [];
  (function ino(n) { if (!n) return; ino(n.left); seq.push(n.val); nodes.push(n); ino(n.right); })(root);
  A.step('An in-order walk of a BST must be increasing. Look for the places where it goes down.', A.tree('tree', root), A.arr('in-order', seq));
  let first = null, second = null;
  for (let i = 1; i < seq.length; i++) if (seq[i] < seq[i - 1]) { if (first === null) first = i - 1; second = i; A.step(`${seq[i - 1]} > ${seq[i]}: a descent.`, A.arr('in-order', seq, { hl: { [i - 1]: 'bad', [i]: 'bad' } })); }
  A.step(`The swapped values are ${seq[first]} and ${seq[second]}. Swap them back.`, A.tree('tree', root, { hl: { [nodes[first].id]: 'bad', [nodes[second].id]: 'bad' } }));
  [nodes[first].val, nodes[second].val] = [nodes[second].val, nodes[first].val];
  A.step('The tree is a valid BST again; only two values moved.', A.tree('tree', root, { hl: { [nodes[first].id]: 'ok', [nodes[second].id]: 'ok' } }));
}
A.scenario('Far apart', '[3,1,4,null,null,2]', () => run([3, 1, 4, null, null, 2]));
""",
        ),
    ],
)
