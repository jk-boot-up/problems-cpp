"""1008. Construct Binary Search Tree from Preorder Traversal"""

PROBLEM = dict(
    num=1008,
    slug='construct-binary-search-tree-from-preorder-traversal',
    title='Construct Binary Search Tree from Preorder Traversal',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Build the binary search tree that has the given preorder traversal (root, left subtree, right subtree).

**Example**
```
[8,5,1,7,10,12] → [8,5,10,1,7,null,12]
[1,3]           → [1,null,3]
```

**Constraints**
* up to `100` different values
""",
    test=r"""
static BstFromPreorder solution;

TEST(examples) {
    expectEqual(TreeNode::toList(TreeNode::of({8, 5, 10, 1, 7, null, 12})),
                TreeNode::toList(solution.bstFromPreorder({8, 5, 1, 7, 10, 12})));
    expectEqual(TreeNode::toList(TreeNode::of({1, null, 3})), TreeNode::toList(solution.bstFromPreorder({1, 3})));
    expectEqual(TreeNode::toList(TreeNode::of({3, 2, null, 1})), TreeNode::toList(solution.bstFromPreorder({3, 2, 1})));
}
""",
    versions=[
        dict(
            name='Insert one by one',
            idea='Insert each value into the search tree in the given order.',
            approach=r"""
**Ordinary insertion.** The preorder lists every parent before its children, so inserting in this order recreates the same tree.

* Time: **O(n²)** — for a chain; O(n log n) for a balanced tree.
* Space: **O(1)** — besides the tree.
""",
            code=r"""
class BstFromPreorder {
public:
    TreeNode* bstFromPreorder(const std::vector<int>& preorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        for (int i = 1; i < std::ssize(preorder); ++i) {
            TreeNode* at = root;
            TreeNode* node = new TreeNode(preorder[i]);
            while (true) {
                if (node->val < at->val) {
                    if (at->left == nullptr) {
                        at->left = node;
                        break;
                    }
                    at = at->left;
                } else {
                    if (at->right == nullptr) {
                        at->right = node;
                        break;
                    }
                    at = at->right;
                }
            }
        }
        return root;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P) {
  const R = A.node(P[0]); A.step(`${P[0]} is the root.`, A.arr('preorder', P, { hl: { 0: 'cur' } }), A.tree('tree', R)); P.slice(1).forEach((v, i) => { let a = R; const w = [], hl = {}; while (true) { hl[a.id] = 'sel'; const s = v < a.val ? 'left' : 'right'; w.push(`${s} of ${a.val}`); if (!a[s]) { a[s] = A.node(v); hl[a[s].id] = 'ok'; break; } a = a[s]; } A.step(`Insert ${v}: ${w.join(', ')}.`, A.arr('preorder', P, { hl: { [i + 1]: 'cur' } }), A.tree('tree', R, { hl })); }); A.step('All values are placed.', A.tree('Result', R));
}
A.scenario('Both sides', '[8,5,1,7,10,12]', () => run([8, 5, 1, 7, 10, 12]));
""",
        ),
        dict(
            name='Stack of open ancestors',
            idea='Pop all smaller ancestors; the last one popped gets the new node as its right child.',
            approach=r"""
**Iterative.** The stack holds nodes that can still get a right child. A smaller value becomes the left child of the top. A larger one belongs to the right of the last popped node.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class BstFromPreorder {
public:
    TreeNode* bstFromPreorder(const std::vector<int>& preorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        std::stack<TreeNode*> stack;
        stack.push(root);
        for (int i = 1; i < std::ssize(preorder); ++i) {
            TreeNode* node = new TreeNode(preorder[i]);
            TreeNode* parent = nullptr;
            while (!stack.empty() && stack.top()->val < node->val) {
                parent = stack.top();
                stack.pop();
            }
            if (parent != nullptr) parent->right = node;
            else stack.top()->left = node;
            stack.push(node);
        }
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P) {
  const R = A.node(P[0]), S = [R]; A.step(`${P[0]} is the root.`, A.tree('tree', R), A.stack('stack', S.map(x => x.val))); P.slice(1).forEach(v => { const n = A.node(v); let p = null; const o = []; while (S.length && S.at(-1).val < v) { p = S.pop(); o.push(p.val); } if (p) p.right = n; else S.at(-1).left = n; const q = p || S.at(-1); S.push(n); A.step(p ? `${v}: pop ${o.join(', ')}; it goes to the right of ${p.val}.` : `${v} is smaller than the top: left child of ${q.val}.`, A.tree('tree', R, { hl: { [n.id]: 'ok', [q.id]: 'cur' } }), A.stack('stack', S.map(x => x.val))); }); A.step('All values are placed.', A.tree('Result', R));
}
A.scenario('Both sides', '[8,5,1,7,10,12]', () => run([8, 5, 1, 7, 10, 12]));
""",
        ),
        dict(
            name='Recursion with an upper bound',
            idea='Take values one after the other as long as they fit below the current bound.',
            approach=r"""
**One shared index.** The next value becomes the root of the current subtree if it is smaller than the bound. Its left subtree may only take values smaller than itself, its right subtree values below the old bound. A value that is too large is left for an ancestor.

* Time: **O(n)** — each value becomes a node once.
* Space: **O(n)** — recursion depth for a chain.
""",
            code=r"""
class BstFromPreorder {
    int next = 0;

public:
    TreeNode* bstFromPreorder(const std::vector<int>& preorder) {
        next = 0;
        return build(preorder, INT_MAX);
    }

private:
    TreeNode* build(const std::vector<int>& values, int bound) {
        if (next == std::ssize(values) || values[next] > bound) return nullptr;
        TreeNode* node = new TreeNode(values[next++]);
        node->left = build(values, node->val);
        node->right = build(values, bound);
        return node;
    }
};
""",
            trace=r"""
function run(P) {
  let k = 0, R = null; A.step('Read the values from left to right.', A.arr('preorder', P)); const f = (b, set) => { if (k === P.length || P[k] > b) return; const n = A.node(P[k]); set(n); R ||= n; A.step(`${n.val} ${b === Infinity ? 'fits: there is no bound' : `is below the bound ${b}`}.`, A.arr('preorder', P, { hl: { [k]: 'cur' } }), A.tree('tree', R, { hl: { [n.id]: 'ok' } })); k++; f(n.val, x => (n.left = x)); if (k < P.length && P[k] <= b) f(b, x => (n.right = x)); }; f(Infinity, () => {}); A.step('All values are placed.', A.tree('Result', R));
}
A.scenario('Both sides', '[8,5,1,7,10,12]', () => run([8, 5, 1, 7, 10, 12]));
A.scenario('Zigzag', '[4,2,3,9,6]', () => run([4, 2, 3, 9, 6]));
""",
        ),
    ],
)
