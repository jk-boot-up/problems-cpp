"""538. Convert BST to Greater Tree"""

PROBLEM = dict(
    num=538,
    slug='convert-bst-to-greater-tree',
    title='Convert BST to Greater Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Change every node's value in a BST to the sum of its original value and all values **greater** than it.

**Example**
```
[4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]
  → [30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]
[0,null,1] → [1,null,1]
```

**Constraints**
* `0 <= n <= 10^4`; values are unique
""",
    test=r"""
static BSTToGreaterTree solution;

TEST(examples) {
    expectEqual({30, 36, 21, 36, 35, 26, 15, std::nullopt, std::nullopt, std::nullopt, 33, std::nullopt, std::nullopt,
                 std::nullopt, 8},
                TreeNode::toList(solution.convertBST(
                    TreeNode::of({4, 1, 6, 0, 2, 5, 7, null, null, null, 3, null, null, null, 8}))));
    expectEqual({1, std::nullopt, 1}, TreeNode::toList(solution.convertBST(TreeNode::of({0, null, 1}))));
    expectTrue(solution.convertBST(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Collect the nodes in order',
            idea='Put all nodes into a sorted list and add from the end.',
            approach=r"""
**Two steps.** After the in-order traversal, all larger values stand behind a node in the list. Going backwards, each node gets its own value plus the new value of its successor.

* Time: **O(n)** — traversal and one pass.
* Space: **O(n)** — references to all nodes.
""",
            code=r"""
class BSTToGreaterTree {
public:
    TreeNode* convertBST(TreeNode* root) {
        std::vector<TreeNode*> nodes;
        collect(root, nodes);
        for (int i = std::ssize(nodes) - 2; i >= 0; --i) nodes[i]->val += nodes[i + 1]->val;
        return root;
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
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = []; const f = x => { if (!x) return; f(x.left); L.push(x); f(x.right); }; f(R); const W = () => L.map(x => x.val); A.step('The tree.', A.tree('tree', R)); A.step('All nodes in increasing order.', A.tree('tree', R), A.arr('nodes', W())); for (let i = L.length - 2; i >= 0; i--) { const o = L[i].val; L[i].val += L[i + 1].val; A.step(`${o} + ${L[i + 1].val} = ${L[i].val}.`, A.tree('tree', R, { hl: { [L[i].id]: 'ok', [L[i + 1].id]: 'sel' } }), A.arr('nodes', W(), { hl: { [i]: 'ok', [i + 1]: 'sel' } })); } A.step('Done.', A.tree('Result', R));
}
A.scenario('Nine nodes', 'values 0 to 8', () => run([4, 1, 6, 0, 2, 5, 7, null, null, null, 3, null, null, null, 8]));
""",
        ),
        dict(
            name='Reverse in-order with a running sum',
            idea='Visit nodes from largest to smallest (reverse in-order) and keep a running sum.',
            approach=r"""
**Right, root, left.** A reverse in-order walk visits values in decreasing order. Keep `sum` of everything visited; add the current value
to it and store `sum` in the node.

* Time: **O(n)** — every node is visited once.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class BSTToGreaterTree {
    int sum = 0;

public:
    TreeNode* convertBST(TreeNode* root) {
        sum = 0;
        walk(root);
        return root;
    }

private:
    void walk(TreeNode* node) {
        if (node == nullptr) return;
        walk(node->right);
        sum += node->val;
        node->val = sum;
        walk(node->left);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let sum = 0;
  A.step('Visit the largest value first: right subtree, then the node, then the left subtree.', A.tree('tree', root), A.vars({ sum }));
  (function walk(n) {
    if (!n) return;
    walk(n.right);
    const old = n.val; sum += old; n.val = sum; hl[n.id] = 'ok';
    A.step(`${old}: running sum ${sum - old} + ${old} = ${sum}. Store it.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }), A.vars({ sum }));
    walk(n.left);
  })(root);
  A.step('Every node now holds itself plus everything greater.', A.tree('tree', root, { hl }));
}
A.scenario('Example', '[4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]', () => run([4, 1, 6, 0, 2, 5, 7, null, null, null, 3, null, null, null, 8]));
""",
        ),
    ],
)
