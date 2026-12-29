"""236. Lowest Common Ancestor of a Binary Tree"""

PROBLEM = dict(
    num=236,
    slug='lowest-common-ancestor-of-a-binary-tree',
    title='Lowest Common Ancestor of a Binary Tree',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Given a binary tree and two of its nodes `p` and `q`, return their **lowest common ancestor**: the deepest node that has both `p`
and `q` as descendants (a node counts as a descendant of itself).

**Example 1**
```
Input:  root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
Output: 3
```

**Example 2**
```
Input:  same tree, p = 5, q = 4
Output: 5
```

**Constraints**
* `2 <= n <= 10^5`; values are unique; `p != q`; both exist in the tree.
""",
    test=r"""
static LowestCommonAncestor solution;

static TreeNode* find(TreeNode* n, int val) {
    if (n == nullptr || n->val == val) return n;
    TreeNode* l = find(n->left, val);
    return l != nullptr ? l : find(n->right, val);
}

static TreeNode* root = TreeNode::of({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});

TEST(differentSides) { expectEqual(3, solution.lowestCommonAncestor(root, find(root, 5), find(root, 1))->val); }

TEST(ancestorOfItself) { expectEqual(5, solution.lowestCommonAncestor(root, find(root, 5), find(root, 4))->val); }

TEST(deepPair) { expectEqual(2, solution.lowestCommonAncestor(root, find(root, 7), find(root, 4))->val); }
""",
    versions=[
        dict(
            name='Parent map and ancestor set',
            idea="Record every node's parent, collect p's ancestors in a set, then climb from q until hitting one.",
            approach=r"""
**Parent pointers.** Traverse once to fill a `MyHashMap<node, parent>`. Put all ancestors of `p` (including `p`) in a `MyHashSet`.
Climb from `q` until reaching a node in that set.

* Time: **O(n)** — one traversal plus two climbs.
* Space: **O(n)** — the parent map.
""",
            code=r"""
class LowestCommonAncestor {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        MyHashMap<TreeNode*, TreeNode*> parent;
        std::stack<TreeNode*> stack;
        stack.push(root);
        parent[root] = nullptr;
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            if (n->left != nullptr) {
                parent[n->left] = n;
                stack.push(n->left);
            }
            if (n->right != nullptr) {
                parent[n->right] = n;
                stack.push(n->right);
            }
        }
        MyHashSet<TreeNode*> ancestors;
        for (TreeNode* a = p; a != nullptr; a = parent.at(a)) ancestors.insert(a);
        TreeNode* b = q;
        while (!ancestors.contains(b)) b = parent.at(b);
        return b;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr, pv, qv) {
  const root = A.mkTree(arr), par = new Map(), stack = [root];
  par.set(root, null);
  while (stack.length) { const n = stack.pop(); [n.left, n.right].forEach(c => { if (c) { par.set(c, n); stack.push(c); } }); }
  const find = (n, v) => (!n ? null : n.val === v ? n : find(n.left, v) || find(n.right, v));
  const p = find(root, pv), q = find(root, qv), anc = new Set(), hl = {};
  A.step('Traverse once and record every node’s parent.', A.tree('tree', root), A.hashTable('node → parent', new Map([...par].map(([k, v]) => [k.val, v ? v.val : 'null']))));
  for (let a = p; a; a = par.get(a)) { anc.add(a.val); hl[a.id] = 'sel'; }
  A.step(`Climb from ${pv} to the root, storing every ancestor in a set.`, A.tree('tree', root, { hl }), A.hashTable('ancestors of p', anc));
  let b = q; while (!anc.has(b.val)) { hl[b.id] = 'cur'; b = par.get(b); }
  hl[b.id] = 'ok';
  A.step(`Climb from ${qv} until we hit an ancestor of ${pv}: ${b.val}. That is the LCA.`, A.tree('tree', root, { hl }), A.text('Result', b.val, 'ok'));
}
A.scenario('Deep pair', 'p = 7, q = 0', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 7, 0));
""",
        ),
        dict(
            name='Recursive search',
            idea='A node is the LCA when p and q are found in different subtrees, or the node is one of them and the other is below.',
            approach=r"""
**Bubble up what you find.** `lca(n)` returns `n` if `n` is null, `p` or `q`. Otherwise recurse into both children: if both return a
node, `n` is the split point, so return `n`. Otherwise return whichever side found something.

* Time: **O(n)** — each node is visited at most once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class LowestCommonAncestor {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        if (root == nullptr || root == p || root == q) return root;
        TreeNode* left = lowestCommonAncestor(root->left, p, q);
        TreeNode* right = lowestCommonAncestor(root->right, p, q);
        if (left != nullptr && right != nullptr) return root;
        return left != nullptr ? left : right;
    }
};
""",
            trace=r"""
function run(arr, pv, qv) {
  const root = A.mkTree(arr), hl = {};
  const find = (n, v) => (!n ? null : n.val === v ? n : find(n.left, v) || find(n.right, v));
  const p = find(root, pv), q = find(root, qv);
  hl[p.id] = hl[q.id] = 'alt';
  A.step(`Find the lowest common ancestor of ${pv} and ${qv} (purple). Each call reports which target, if any, it found below.`, A.tree('tree', root, { hl }));
  const res = (function lca(n) {
    if (!n) return null;
    if (n === p || n === q) { A.step(`${n.val} is a target. Report it upward without looking further down.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } })); return n; }
    const l = lca(n.left), r = lca(n.right);
    if (l && r) { hl[n.id] = 'ok'; A.step(`${n.val} receives ${l.val} from the left and ${r.val} from the right, so it is the split point: the LCA.`, A.tree('tree', root, { hl })); return n; }
    const got = l || r;
    if (got) A.step(`${n.val} found only ${got.val} below it. Pass ${got.val} up.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'sel' } }));
    return got;
  })(root);
  A.step(`The lowest common ancestor is ${res.val}.`, A.tree('tree', root, { hl: { ...hl, [res.id]: 'ok' } }), A.text('Result', res.val, 'ok'));
}
A.scenario('Different subtrees', 'p = 5, q = 1', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 1));
A.scenario('One is the ancestor', 'p = 5, q = 4', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 4));
""",
        ),
    ],
)
