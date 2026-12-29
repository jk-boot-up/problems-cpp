"""1382. Balance a Binary Search Tree"""

PROBLEM = dict(
    num=1382,
    slug='balance-a-binary-search-tree',
    title='Balance a Binary Search Tree',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Return a balanced binary search tree with the same values: the depths of the two subtrees of each node differ by at most 1. Any such tree is accepted.

**Example**
```
[1,null,2,null,3,null,4] → for example [2,1,3,null,null,null,4]
[2,1,3]                  → [2,1,3]
```

**Constraints**
* `1` to `10^4` nodes
""",
    test=r"""
static BalanceTree solution;

/** Checks that the tree is balanced, collects its values in order and returns its height. */
static int walk(TreeNode* n, std::vector<int>& order) {
    if (n == nullptr) return 0;
    int l = walk(n->left, order);
    order.push_back(n->val);
    int r = walk(n->right, order);
    expectTrue(std::abs(l - r) <= 1);
    return std::max(l, r) + 1;
}

static void check(int height, TreeNode* root, const std::vector<int>& values) {
    std::vector<int> order;
    expectEqual(height, walk(solution.balanceBST(root), order));
    expectEqual(values, order);
}

TEST(examples) {
    check(3, TreeNode::of({1, null, 2, null, 3, null, 4}), {1, 2, 3, 4});
    check(2, TreeNode::of({2, 1, 3}), {1, 2, 3});
    check(3, TreeNode::of({6, 5, 7, 4, null, null, null, 3}), {3, 4, 5, 6, 7});
    check(1, TreeNode::of({8}), {8});
}
""",
    versions=[
        dict(
            name='Rotations only',
            idea='Turn the tree into a chain, then fold the chain several times (Day–Stout–Warren).',
            approach=r"""
**In place.** Right rotations remove all left children until only a chain to the right is left. Then left rotations at every second node fold it: first so often that the lowest level gets its remaining nodes, then with half the count each time. No recursion and no list are needed.

* Time: **O(n)** — each phase needs fewer than `n` rotations.
* Space: **O(1)** — a few pointers.
""",
            code=r"""
class BalanceTree {
public:
    TreeNode* balanceBST(TreeNode* root) {
        TreeNode* top = new TreeNode(0);
        top->right = root;
        int size = 0;
        for (TreeNode* tail = top; tail->right != nullptr;) {
            TreeNode* node = tail->right;
            TreeNode* left = node->left;
            if (left == nullptr) {
                tail = node;
                ++size;
            } else {
                node->left = left->right;  // rotate right
                left->right = node;
                tail->right = left;
            }
        }
        int full = static_cast<int>(std::bit_floor(static_cast<unsigned>(size + 1))) - 1;  // largest perfect tree
        fold(top, size - full);
        for (int count = full / 2; count > 0; count /= 2) fold(top, count);
        return top->right;
    }

private:
    void fold(TreeNode* top, int count) {
        TreeNode* above = top;
        for (int i = 0; i < count; ++i) {
            TreeNode* node = above->right;
            TreeNode* next = node->right;
            node->right = next->left;  // rotate left
            next->left = node;
            above->right = next;
            above = next;
        }
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const T = A.node(0); T.right = A.mkTree(a); let n = 0; const V = h => A.tree('tree', T.right, { hl: h }); A.step('First remove all left children by right rotations.', V({})); for (let t = T; t.right; ) { const x = t.right, l = x.left; if (!l) { t = x; n++; } else { x.left = l.right; l.right = x; t.right = l; A.step(`Rotate ${x.val} to the right, ${l.val} moves up.`, V({ [l.id]: 'ok', [x.id]: 'cur' })); } } let f = 1; while (2 * f <= n + 1) f *= 2; f--; A.step(`A chain of ${n} nodes. The largest perfect tree has ${f}, so fold ${n - f} time${n - f === 1 ? '' : 's'} first.`, V({})); const g = c => { let u = T; for (let i = 0; i < c; i++) { const x = u.right, y = x.right; x.right = y.left; y.left = x; u.right = y; u = y; A.step(`Rotate ${x.val} to the left, ${y.val} moves up.`, V({ [y.id]: 'ok', [x.id]: 'cur' })); } }; g(n - f); for (let c = f >> 1; c; c >>= 1) g(c); A.step('Balanced.', A.tree('Result', T.right));
}
A.scenario('A chain', '5 nodes', () => run([1, null, 2, null, 3, null, 4, null, 5]));
A.scenario('Leaning to the left', '6 nodes', () => run([9, 7, 10, 5, 8, null, null, 3]));
""",
        ),
        dict(
            name='Rebuild from the sorted order',
            idea='The in-order traversal is sorted; always take the middle node as the root.',
            approach=r"""
**Two steps.** Collect the nodes in sorted order. Then the middle node of a range becomes the root, and both halves are built in the same way. Their sizes differ by at most one, so their depths do too. The nodes are reused.

* Time: **O(n)** — each node once per step.
* Space: **O(n)** — the list of nodes.
""",
            code=r"""
class BalanceTree {
public:
    TreeNode* balanceBST(TreeNode* root) {
        std::vector<TreeNode*> sorted;
        collect(root, sorted);
        return build(sorted, 0, static_cast<int>(sorted.size()) - 1);
    }

private:
    void collect(TreeNode* node, std::vector<TreeNode*>& sorted) {
        if (node == nullptr) return;
        collect(node->left, sorted);
        sorted.push_back(node);
        collect(node->right, sorted);
    }

    TreeNode* build(const std::vector<TreeNode*>& sorted, int from, int to) {
        if (from > to) return nullptr;
        int mid = (from + to) / 2;
        TreeNode* root = sorted[mid];
        root->left = build(sorted, from, mid - 1);
        root->right = build(sorted, mid + 1, to);
        return root;
    }
};
""",
            trace=r"""
function run(a) {
  const R = A.mkTree(a), S = []; A.step('The tree is not balanced.', A.tree('tree', R)); (function f(n) { if (!n) return; f(n.left); S.push(n); f(n.right); })(R); const V = S.map(n => n.val); A.step('In-order traversal gives the sorted values.', A.arr('sorted', V)); S.forEach(n => (n.left = n.right = null)); let T = null; (function b(l, r, p, k) { if (l > r) return; const m = (l + r) >> 1; if (p) p[k] = S[m]; else T = S[m]; A.step(`Range ${l} to ${r}: ${V[m]} is the middle${p ? `, ${k} child of ${p.val}` : ' and becomes the root'}.`, A.arr('sorted', V, { range: [l, r], hl: { [m]: 'cur' } }), A.tree('new tree', T, { hl: { [S[m].id]: 'cur' } })); b(l, m - 1, S[m], 'left'); b(m + 1, r, S[m], 'right'); })(0, S.length - 1, null); A.step('Balanced.', A.tree('Result', T));
}
A.scenario('A chain', '5 nodes', () => run([1, null, 2, null, 3, null, 4, null, 5]));
A.scenario('Leaning to the left', '6 nodes', () => run([9, 7, 10, 5, 8, null, null, 3]));
""",
        ),
    ],
)
