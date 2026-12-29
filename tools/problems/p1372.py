"""1372. Longest ZigZag Path in a Binary Tree"""

PROBLEM = dict(
    num=1372,
    slug='longest-zigzag-path-in-a-binary-tree',
    title='Longest ZigZag Path in a Binary Tree',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
A zigzag path alternates between left and right child moves. Its length is the number of edges. Return the longest zigzag path in the tree.

**Example**
```
[1,null,1,1,1,null,null,1,1,null,1,null,null,null,1] → 3
[1,1,1,null,1,null,null,1,1,null,1]                  → 4
```

**Constraints**
* `1 <= n <= 5 * 10^4`
""",
    test=r"""
static LongestZigZag solution;

TEST(examples) {
    expectEqual(
        3, solution.longestZigZag(TreeNode::of({1, null, 1, 1, 1, null, null, 1, 1, null, 1, null, null, null, 1})));
    expectEqual(4, solution.longestZigZag(TreeNode::of({1, 1, 1, null, 1, null, null, 1, 1, null, 1})));
    expectEqual(0, solution.longestZigZag(TreeNode::of({1})));
}
""",
    versions=[
        dict(
            name='Walk from every node',
            idea='Begin a zigzag at each node in both directions.',
            approach=r"""
**Brute force.** From a start and a first direction, the way is fixed: change the side after every step. Long ways are walked again from each of their nodes.

* Time: **O(n · h)** — two ways per node; O(n²) for one long zigzag.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class LongestZigZag {
public:
    int longestZigZag(TreeNode* root) {
        if (root == nullptr) return 0;
        int here = std::max(walk(root, true), walk(root, false));
        return std::max(here, std::max(longestZigZag(root->left), longestZigZag(root->right)));
    }

private:
    int walk(TreeNode* node, bool left) {
        int steps = -1;
        for (; node != nullptr; left = !left, ++steps) node = left ? node->left : node->right;
        return steps;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let b = 0; A.step('Try both first directions at each node.', A.tree('tree', R)); const f = x => { if (!x) return; for (const s of ['left', 'right']) { const P = []; let y = x[s], l = s === 'left'; while (y) { P.push(y); l = !l; y = l ? y.left : y.right; } if (!P.length) continue; const n = P.length > b; b = Math.max(b, P.length); A.step(`Begin to the ${s}: ${P.length} step${P.length > 1 ? 's' : ''}${n ? ', a new maximum' : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(p => [p.id, n ? 'ok' : 'sel'])), [x.id]: 'cur' } }), A.vars({ best: b })); } f(x.left); f(x.right); }; f(R); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four steps', '[1,2,3,null,4,null,null,5,6,null,7]', () => run([1, 2, 3, null, 4, null, null, 5, 6, null, 7]));
""",
        ),
        dict(
            name='DFS with two lengths',
            idea='Each node knows the zigzag length arriving from the left and from the right; turning extends, going straight restarts.',
            approach=r"""
**Carry both directions.** `dfs(node, leftLen, rightLen)`: `leftLen` is the zigzag length if the last move was to the left (so the next
must go right). Going left continues `rightLen + 1` and resets the other to 0; going right continues `leftLen + 1`.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class LongestZigZag {
    int best = 0;

public:
    int longestZigZag(TreeNode* root) {
        best = 0;
        dfs(root, 0, 0);
        return best;
    }

private:
    /** left: length of a zigzag that arrived here by a left move; right: by a right move. */
    void dfs(TreeNode* n, int left, int right) {
        if (n == nullptr) return;
        best = std::max(best, std::max(left, right));
        dfs(n->left, right + 1, 0);
        dfs(n->right, 0, left + 1);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let best = 0, bestId = null;
  (function dfs(n, l, r) {
    if (!n) return;
    if (Math.max(l, r) > best) { best = Math.max(l, r); bestId = n.id; }
    hl[n.id] = 'sel';
    A.step(`At this node: a zigzag arriving by a left move has length ${l}; by a right move, ${r}. Best ${best}.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }), A.vars({ arrivedLeft: l, arrivedRight: r, best }));
    dfs(n.left, r + 1, 0); dfs(n.right, 0, l + 1);
  })(root, 0, 0);
  A.step(`The longest zigzag has ${best} edges.`, A.tree('tree', root, { hl: { [bestId]: 'ok' } }), A.text('Result', best, 'ok'));
}
A.scenario('Length 4', '[1,1,1,null,1,null,null,1,1,null,1]', () => run([1, 1, 1, null, 1, null, null, 1, 1, null, 1]));
""",
        ),
    ],
)
