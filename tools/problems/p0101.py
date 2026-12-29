"""101. Symmetric Tree"""

PROBLEM = dict(
    num=101,
    slug='symmetric-tree',
    title='Symmetric Tree',
    diff='Easy',
    topic='Binary Tree General',
    spec=r"""
Return `true` if a binary tree is a mirror of itself (symmetric around its centre).

**Example 1**
```
Input:  [1,2,2,3,4,4,3]
Output: true
```

**Example 2**
```
Input:  [1,2,2,null,3,null,3]
Output: false
```

**Constraints**
* `1 <= n <= 1000`; `-100 <= Node.val <= 100`
""",
    test=r"""
static SymmetricTree solution;

TEST(symmetric) { expectTrue(solution.isSymmetric(TreeNode::of({1, 2, 2, 3, 4, 4, 3}))); }

TEST(notSymmetric) { expectFalse(solution.isSymmetric(TreeNode::of({1, 2, 2, null, 3, null, 3}))); }

TEST(single) { expectTrue(solution.isSymmetric(TreeNode::of({1}))); }
""",
    versions=[
        dict(
            name='Iterative queue of pairs',
            idea='Push mirror pairs onto a queue and check them one by one.',
            approach=r"""
**Queue of pairs.** Start with `(root->left, root->right)`. Pop a pair; skip if both null; fail if one is null or the values differ;
otherwise push `(a->left, b->right)` and `(a->right, b->left)`.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — the queue holds about one level.
""",
            code=r"""
class SymmetricTree {
public:
    bool isSymmetric(TreeNode* root) {
        if (root == nullptr) return true;
        std::queue<TreeNode*> queue;
        queue.push(root->left);
        queue.push(root->right);
        while (!queue.empty()) {
            TreeNode* a = queue.front();
            queue.pop();
            TreeNode* b = queue.front();
            queue.pop();
            if (a == nullptr && b == nullptr) continue;
            if (a == nullptr || b == nullptr || a->val != b->val) return false;
            queue.push(a->left);
            queue.push(b->right);
            queue.push(a->right);
            queue.push(b->left);
        }
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), q = [[root.left, root.right]], hl = {};
  while (q.length) {
    const [a, b] = q.shift();
    if (!a && !b) continue;
    if (!a || !b || a.val !== b.val) { [a, b].forEach(x => x && (hl[x.id] = 'bad')); A.step('A pair does not match. Not symmetric.', A.tree('tree', root, { hl }), A.text('Result', 'false', 'bad')); return; }
    hl[a.id] = hl[b.id] = 'ok';
    q.push([a.left, b.right], [a.right, b.left]);
    A.step(`Pair (${a.val}, ${b.val}) matches. Queue its outer and inner child pairs.`, A.tree('tree', root, { hl }), A.arr('queued pairs', q.map(([x, y]) => `(${x ? x.val : '∅'},${y ? y.val : '∅'})`)));
  }
  A.step('All pairs matched. Symmetric.', A.text('Result', 'true', 'ok'));
}
A.scenario('Symmetric', '[1,2,2,3,4,4,3]', () => run([1, 2, 2, 3, 4, 4, 3]));
""",
        ),
        dict(
            name='Recursive mirror check',
            idea='A tree is symmetric when its left subtree mirrors its right: outer pairs and inner pairs must both match.',
            approach=r"""
**Mirror pairs.** `mirror(a, b)`: both null → true; one null or values differ → false; otherwise
`mirror(a->left, b->right) && mirror(a->right, b->left)`. Start with `mirror(root->left, root->right)`.

* Time: **O(n)** — each node is compared once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class SymmetricTree {
public:
    bool isSymmetric(TreeNode* root) { return root == nullptr || mirror(root->left, root->right); }

private:
    bool mirror(TreeNode* a, TreeNode* b) {
        if (a == nullptr || b == nullptr) return a == b;
        return a->val == b->val && mirror(a->left, b->right) && mirror(a->right, b->left);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {};
  A.step('Compare the left subtree with the mirror image of the right subtree.', A.tree('tree', root, { hl: { [root.id]: 'alt' } }));
  function mirror(a, b) {
    if (!a || !b) { if (a !== b) { hl[(a || b).id] = 'bad'; A.step(`Node ${(a || b).val} has no mirror partner. Not symmetric.`, A.tree('tree', root, { hl })); } return a === b; }
    hl[a.id] = hl[b.id] = 'cur';
    if (a.val !== b.val) { hl[a.id] = hl[b.id] = 'bad'; A.step(`${a.val} and ${b.val} are mirror partners but differ. Not symmetric.`, A.tree('tree', root, { hl })); return false; }
    A.step(`${a.val} mirrors ${b.val}. Next compare outer with outer, and inner with inner.`, A.tree('tree', root, { hl }));
    hl[a.id] = hl[b.id] = 'ok';
    return mirror(a.left, b.right) && mirror(a.right, b.left);
  }
  const r = mirror(root.left, root.right);
  A.step(r ? 'Every pair matched, so the tree is symmetric.' : 'A pair did not match.', A.tree('tree', root, { hl }), A.text('Result', String(r), r ? 'ok' : 'bad'));
}
A.scenario('Symmetric', '[1,2,2,3,4,4,3]', () => run([1, 2, 2, 3, 4, 4, 3]));
A.scenario('Not symmetric', '[1,2,2,null,3,null,3]', () => run([1, 2, 2, null, 3, null, 3]));
""",
        ),
    ],
)
