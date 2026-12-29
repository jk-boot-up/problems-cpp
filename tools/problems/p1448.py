"""1448. Count Good Nodes in Binary Tree"""

PROBLEM = dict(
    num=1448,
    slug='count-good-nodes-in-binary-tree',
    title='Count Good Nodes in Binary Tree',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
A node is **good** if no node on the path from the root to it has a greater value. Return the number of good nodes.

**Example**
```
[3,1,4,3,null,1,5] → 4,   [3,3,null,4,2] → 3,   [1] → 1
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static CountGoodNodes solution;

TEST(examples) {
    expectEqual(4, solution.goodNodes(TreeNode::of({3, 1, 4, 3, null, 1, 5})));
    expectEqual(3, solution.goodNodes(TreeNode::of({3, 3, null, 4, 2})));
    expectEqual(1, solution.goodNodes(TreeNode::of({1})));
}
""",
    versions=[
        dict(
            name='Compare with all ancestors',
            idea='Keep the way from the root and test each node against it.',
            approach=r"""
**Direct translation.** A node is good if no node on the way is larger. The way changes by one node per step, but each test reads all of it. Only its maximum would be needed.

* Time: **O(n · h)** — one comparison per ancestor; O(n²) for a chain.
* Space: **O(h)** — the way and the recursion, up to `n`.
""",
            code=r"""
class CountGoodNodes {
public:
    int goodNodes(TreeNode* root) {
        std::deque<int> way;
        return count(root, way);
    }

private:
    int count(TreeNode* node, std::deque<int>& way) {
        if (node == nullptr) return 0;
        int good = 1;
        for (int above : way)
            if (above > node->val) good = 0;
        way.push_front(node->val);
        good += count(node->left, way) + count(node->right, way);
        way.pop_front();
        return good;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), P = [], G = {}; let g = 0; A.step('Test each node against the way from the root.', A.tree('tree', R)); const f = x => { if (!x) return; const b = P.filter(p => p.val > x.val), o = !b.length; if (o) { g++; G[x.id] = 'ok'; } A.step(o ? `${x.val}: no larger node above it, good.` : `${x.val}: ${b[0].val} above it is larger.`, A.tree('tree', R, { hl: { ...G, ...Object.fromEntries(P.map(p => [p.id, b.includes(p) ? 'bad' : 'sel'])), [x.id]: o ? 'ok' : 'cur' } }), A.arr('way', P.map(p => p.val), { noIdx: true }), A.vars({ good: g })); P.push(x); f(x.left); f(x.right); P.pop(); }; f(R); A.step(`${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Four good nodes', '[3,1,4,3,null,1,5]', () => run([3, 1, 4, 3, null, 1, 5]));
A.scenario('Equal values', '[3,3,null,4,2]', () => run([3, 3, null, 4, 2]));
""",
        ),
        dict(
            name='DFS with path maximum',
            idea='Carry the largest value seen on the path from the root; a node is good if it is at least that large.',
            approach=r"""
**Path maximum.** `dfs(node, maxSoFar)`: count the node if `node->val >= maxSoFar`, then recurse with `max(maxSoFar, node->val)`.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class CountGoodNodes {
public:
    int goodNodes(TreeNode* root) { return dfs(root, INT_MIN); }

private:
    int dfs(TreeNode* n, int maxSoFar) {
        if (n == nullptr) return 0;
        int good = n->val >= maxSoFar ? 1 : 0;
        int m = std::max(maxSoFar, n->val);
        return good + dfs(n->left, m) + dfs(n->right, m);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let count = 0;
  (function dfs(n, mx) {
    if (!n) return;
    const good = n.val >= mx; if (good) count++;
    hl[n.id] = good ? 'ok' : 'bad';
    A.step(`${n.val}: the largest value above it is ${mx === -Infinity ? 'none' : mx}. ${good ? 'Good.' : 'Not good.'}`, A.tree('tree', root, { hl: { ...hl, [n.id]: good ? 'ok' : 'bad' } }), A.vars({ good: count }));
    dfs(n.left, Math.max(mx, n.val)); dfs(n.right, Math.max(mx, n.val));
  })(root, -Infinity);
  A.step(`${count} good nodes.`, A.text('Result', count, 'ok'));
}
A.scenario('Classic', '[3,1,4,3,null,1,5]', () => run([3, 1, 4, 3, null, 1, 5]));
""",
        ),
        dict(
            name='Stack of nodes and maxima',
            idea='Each waiting node knows the largest value on its way.',
            approach=r"""
**Iterative.** The maximum is stored together with the node, so nothing has to be taken back when the search changes to another branch.

* Time: **O(n)** — every node once.
* Space: **O(h)** — at most one waiting node per level, up to `n`.
""",
            code=r"""
class CountGoodNodes {
    struct Entry {
        TreeNode* node;
        int largest;
    };

public:
    int goodNodes(TreeNode* root) {
        std::stack<Entry> stack;
        stack.push(Entry{root, root->val});
        int good = 0;
        while (!stack.empty()) {
            Entry e = std::move(stack.top());
            stack.pop();
            if (e.node->val >= e.largest) ++good;
            int largest = std::max(e.largest, e.node->val);
            if (e.node->right != nullptr) stack.push(Entry{e.node->right, largest});
            if (e.node->left != nullptr) stack.push(Entry{e.node->left, largest});
        }
        return good;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), S = [[R, R.val]], H = {}; let g = 0; const W = () => A.stack('node, maximum', S.map(([x, m]) => `${x.val}, ${m}`)); A.step('Begin with the root.', A.tree('tree', R), W()); while (S.length) { const [x, m] = S.pop(), o = x.val >= m, n = Math.max(m, x.val); if (o) { g++; H[x.id] = 'ok'; } if (x.right) S.push([x.right, n]); if (x.left) S.push([x.left, n]); A.step(o ? `${x.val} is not smaller than ${m}: good.` : `${x.val} is smaller than ${m}: not good.`, A.tree('tree', R, { hl: { ...H, [x.id]: o ? 'ok' : 'bad' } }), W(), A.vars({ good: g })); } A.step(`${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Four good nodes', '[3,1,4,3,null,1,5]', () => run([3, 1, 4, 3, null, 1, 5]));
A.scenario('Equal values', '[3,3,null,4,2]', () => run([3, 3, null, 4, 2]));
""",
        ),
    ],
)
