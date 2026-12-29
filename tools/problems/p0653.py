"""653. Two Sum IV - Input is a BST"""

PROBLEM = dict(
    num=653,
    slug='two-sum-iv-input-is-a-bst',
    title='Two Sum IV - Input is a BST',
    diff='Easy',
    topic='Binary Search Tree',
    spec=r"""
Return `true` if two different nodes of the BST have values summing to `k`.

**Example**
```
root = [5,3,6,2,4,null,7], k = 9 → true,   k = 28 → false
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static TwoSumIV solution;

TEST(examples) {
    expectTrue(solution.findTarget(TreeNode::of({5, 3, 6, 2, 4, null, 7}), 9));
    expectFalse(solution.findTarget(TreeNode::of({5, 3, 6, 2, 4, null, 7}), 28));
    expectFalse(solution.findTarget(TreeNode::of({1}), 2));
}
""",
    versions=[
        dict(
            name='Search the partner in the tree',
            idea='For each node, look up the missing number like in any search tree.',
            approach=r"""
**Use the order.** The partner `k - val` is searched from the root. It must be another node, so a number cannot be its own partner.

* Time: **O(n · h)** — one search per node; O(n log n) in a balanced tree, O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class TwoSumIV {
public:
    bool findTarget(TreeNode* root, int k) { return visit(root, root, k); }

private:
    bool visit(TreeNode* node, TreeNode* root, int k) {
        if (node == nullptr) return false;
        int wanted = k - node->val;
        TreeNode* partner = root;
        while (partner != nullptr && partner->val != wanted)
            partner = wanted < partner->val ? partner->left : partner->right;
        return (partner != nullptr && partner != node) || visit(node->left, root, k) || visit(node->right, root, k);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(V, k) {
  const R = A.mkTree(V); A.step(`Search two numbers with the sum ${k}.`, A.tree('tree', R)); const f = x => { if (!x) return false; const w = k - x.val, P = []; let y = R; while (y && y.val !== w) { P.push(y); y = w < y.val ? y.left : y.right; } const o = y && y !== x; A.step(`${x.val} needs ${w}: ${o ? 'found' : y ? 'this is the node itself' : 'not there'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(p => [p.id, 'sel'])), ...(o ? { [y.id]: 'ok' } : {}), [x.id]: 'cur' } })); return o || f(x.left) || f(x.right); }; const r = !!f(R); A.step(r ? 'A pair exists.' : 'No pair exists.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Pair exists', 'k = 9', () => run([5, 3, 6, 2, 4, null, 7], 9));
A.scenario('No pair', 'k = 28', () => run([5, 3, 6, 2, 4, null, 7], 28));
""",
        ),
        dict(
            name='DFS with a seen set',
            idea='Traverse the tree, checking whether k − value has already been seen.',
            approach=r"""
**Hash set.** Visit every node; if `k - val` is in the `MyHashSet`, return true; otherwise add `val`.

* Time: **O(n)** — each node once.
* Space: **O(n)** — the set.
""",
            code=r"""
class TwoSumIV {
public:
    bool findTarget(TreeNode* root, int k) {
        MyHashSet<int> seen;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            if (seen.contains(k - n->val)) return true;
            seen.insert(n->val);
            if (n->left != nullptr) stack.push(n->left);
            if (n->right != nullptr) stack.push(n->right);
        }
        return false;
    }
};
""",
            trace=r"""
function run(arr, k) {
  const root = A.mkTree(arr), seen = new Set(), st = [root], hl = {};
  while (st.length) {
    const n = st.pop();
    if (seen.has(k - n.val)) { hl[n.id] = 'ok'; A.step(`${n.val} needs ${k - n.val}, which was already seen. Found a pair.`, A.tree('BST', root, { hl }), A.hashTable('seen', seen, { hl: k - n.val }), A.text('Result', 'true', 'ok')); return; }
    seen.add(n.val); hl[n.id] = 'sel';
    A.step(`${n.val} needs ${k - n.val}: not seen yet. Remember ${n.val}.`, A.tree('BST', root, { hl: { ...hl, [n.id]: 'cur' } }), A.hashTable('seen', seen, { hl: n.val }));
    if (n.left) st.push(n.left); if (n.right) st.push(n.right);
  }
  A.step('No pair adds up to k.', A.text('Result', 'false', 'bad'));
}
A.scenario('k = 9', 'root = [5,3,6,2,4,null,7]', () => run([5, 3, 6, 2, 4, null, 7], 9));
""",
        ),
    ],
)
