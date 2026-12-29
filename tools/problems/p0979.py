"""979. Distribute Coins in Binary Tree"""

PROBLEM = dict(
    num=979,
    slug='distribute-coins-in-binary-tree',
    title='Distribute Coins in Binary Tree',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
A binary tree has `n` nodes and `n` coins in total (`node.val` coins on each node). One move sends one coin across one edge. Return the
fewest moves so that every node has exactly one coin.

**Example**
```
[3,0,0] → 2
[0,3,0] → 3
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static DistributeCoins solution;

TEST(examples) {
    expectEqual(2, solution.distributeCoins(TreeNode::of({3, 0, 0})));
    expectEqual(3, solution.distributeCoins(TreeNode::of({0, 3, 0})));
    expectEqual(2, solution.distributeCoins(TreeNode::of({1, 0, 2})));
    expectEqual(0, solution.distributeCoins(TreeNode::of({1})));
    expectEqual(4, solution.distributeCoins(TreeNode::of({1, 0, 0, null, 3})));
}
""",
    versions=[
        dict(
            name='Compute each subtree again',
            idea='For every edge, count the nodes and the coins below it.',
            approach=r"""
**One edge at a time.** A subtree with `k` nodes and `c` coins must send or receive exactly `|c - k|` coins over the edge to its parent. The sum over all edges is the number of moves. Here, each subtree is counted from scratch.

* Time: **O(n · h)** — each node is counted once for every ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.
""",
            code=r"""
class DistributeCoins {
public:
    int distributeCoins(TreeNode* root) {
        if (root == nullptr) return 0;
        return std::abs(balance(root)) + distributeCoins(root->left) + distributeCoins(root->right);
    }

private:
    int balance(TreeNode* node) {
        return node == nullptr ? 0 : node->val - 1 + balance(node->left) + balance(node->right);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V); let m = 0; const I = x => (x ? [x, ...I(x.left), ...I(x.right)] : []); A.step('Each node shows its coins.', A.tree('tree', R)); for (const x of I(R)) { const S = I(x), c = S.reduce((a, y) => a + y.val, 0), k = S.length, d = Math.abs(c - k); m += d; A.step(x === R ? `Whole tree: ${k} nodes and ${c} coins, balanced.` : `Subtree with ${k} node${k > 1 ? 's' : ''} and ${c} coin${c === 1 ? '' : 's'}: ${d ? `${d} move${d > 1 ? 's' : ''} over the edge above` : 'no move needed'}.`, A.tree('tree', R, { hl: Object.fromEntries(S.map(y => [y.id, y === x ? 'cur' : 'sel'])) }), A.vars({ moves: m })); } A.step(`${m} move${m === 1 ? '' : 's'}.`, A.text('Result', m, 'ok'));
}
A.scenario('Coins in a leaf', '[0,3,0]', () => run([0, 3, 0]));
A.scenario('Coins further down', '[1,0,0,null,3]', () => run([1, 0, 0, null, 3]));
""",
        ),
        dict(
            name='Post-order surplus',
            idea='Every edge must carry the surplus (or deficit) of the subtree below it; the answer is the sum of |surplus| over all edges.',
            approach=r"""
**Edge flow.** A subtree with `s` nodes and `c` coins has surplus `c - s`. Exactly `|c - s|` coins must cross the edge above it (out if
positive, in if negative), and that is achievable. A post-order walk returns `node->val - 1 + left + right`, adding `|left| + |right|` to
the move count.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class DistributeCoins {
    int moves = 0;

public:
    int distributeCoins(TreeNode* root) {
        moves = 0;
        surplus(root);
        return moves;
    }

private:
    int surplus(TreeNode* node) {
        if (node == nullptr) return 0;
        int l = surplus(node->left), r = surplus(node->right);
        moves += std::abs(l) + std::abs(r);
        return node->val - 1 + l + r;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let moves = 0;
  A.step('Each subtree reports its surplus: coins minus nodes. That many coins must cross the edge above it.', A.tree('tree (coins)', root));
  (function go(n) {
    if (!n) return 0;
    const l = go(n.left), r = go(n.right); moves += Math.abs(l) + Math.abs(r);
    const s = n.val - 1 + l + r; hl[n.id] = s === 0 ? 'ok' : s > 0 ? 'cur' : 'bad';
    A.step(`Node with ${n.val} coin${n.val === 1 ? '' : 's'}: children report ${l} and ${r}, costing ${Math.abs(l) + Math.abs(r)} move${Math.abs(l) + Math.abs(r) === 1 ? '' : 's'}. Its subtree's surplus is ${s}${s > 0 ? ' (send up)' : s < 0 ? ' (needs coins from above)' : ''}.`, A.tree('tree (coins)', root, { hl }), A.vars({ moves }));
    return s;
  })(root);
  A.step(`Total moves: ${moves}.`, A.text('Result', moves, 'ok'));
}
A.scenario('Coins in a leaf', '[0,3,0]', () => run([0, 3, 0]));
A.scenario('Deeper', '[1,0,0,null,3]', () => run([1, 0, 0, null, 3]));
""",
        ),
    ],
)
