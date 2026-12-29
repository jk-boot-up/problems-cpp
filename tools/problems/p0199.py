"""199. Binary Tree Right Side View"""

PROBLEM = dict(
    num=199,
    slug='binary-tree-right-side-view',
    title='Binary Tree Right Side View',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
Imagine standing on the right side of a binary tree. Return the values you can see, from top to bottom.

**Example 1**
```
Input:  [1,2,3,null,5,null,4]
Output: [1,3,4]
```

**Example 2**
```
Input:  [1,2,3,4,null,null,null,5]
Output: [1,3,4,5]
```

**Constraints**
* `0 <= n <= 100`
""",
    test=r"""
static RightSideView solution;

TEST(example1) { expectEqual({1, 3, 4}, solution.rightSideView(TreeNode::of({1, 2, 3, null, 5, null, 4}))); }

TEST(leftDeeper) { expectEqual({1, 3, 4, 5}, solution.rightSideView(TreeNode::of({1, 2, 3, 4, null, null, null, 5}))); }

TEST(empty) { expectEqual({}, solution.rightSideView(nullptr)); }
""",
    versions=[
        dict(
            name='Right-first DFS',
            idea='Visit right children before left; the first node reached at each depth is visible.',
            approach=r"""
**DFS, right child first.** When `depth == out.size()`, this is the first node seen at that depth, and right-first order makes
it the rightmost.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class RightSideView {
public:
    std::vector<int> rightSideView(TreeNode* root) {
        std::vector<int> out;
        dfs(root, 0, out);
        return out;
    }

private:
    void dfs(TreeNode* n, int depth, std::vector<int>& out) {
        if (n == nullptr) return;
        if (depth == std::ssize(out)) out.push_back(n->val);
        dfs(n->right, depth + 1, out);
        dfs(n->left, depth + 1, out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {};
  (function dfs(n, d) {
    if (!n) return;
    const first = d === out.length; if (first) out.push(n.val);
    hl[n.id] = first ? 'ok' : 'dim';
    A.step(first ? `${n.val} is the first node reached at depth ${d}, so it is visible.` : `${n.val} is at depth ${d}, which already has a visible node. It is hidden.`, A.tree('tree', root, { hl }), A.arr('view', out));
    dfs(n.right, d + 1); dfs(n.left, d + 1);
  })(root, 0);
}
A.scenario('Left side is deeper', '[1,2,3,4,null,null,null,5]', () => run([1, 2, 3, 4, null, null, null, 5]));
""",
        ),
        dict(
            name='Level-order BFS',
            idea='Standing on the right, you see the last node of every level.',
            approach=r"""
**BFS by levels.** Process the queue one level at a time; the last node popped in each level is visible.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class RightSideView {
public:
    std::vector<int> rightSideView(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (size == 1) out.push_back(n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {}; let q = [root];
  A.step('Visit the tree level by level. The last node of each level is what you see from the right.', A.tree('tree', root));
  while (q.length) {
    const last = q[q.length - 1]; out.push(last.val);
    q.forEach(n => (hl[n.id] = 'sel')); hl[last.id] = 'ok';
    A.step(`Level ${q.map(n => n.val).join(', ')}: the rightmost node is ${last.val}.`, A.tree('tree', root, { hl }), A.arr('queue', q.map(n => n.val), { hl: { [q.length - 1]: 'ok' } }), A.arr('view', out));
    q.forEach(n => hl[n.id] === 'sel' && (hl[n.id] = 'dim'));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
  A.step(`Right side view: [${out}].`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Classic', '[1,2,3,null,5,null,4]', () => run([1, 2, 3, null, 5, null, 4]));
A.scenario('Left side is deeper', '[1,2,3,4,null,null,null,5]', () => run([1, 2, 3, 4, null, null, null, 5]));
""",
        ),
    ],
)
