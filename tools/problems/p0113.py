"""113. Path Sum II"""

PROBLEM = dict(
    num=113,
    slug='path-sum-ii',
    title='Path Sum II',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Return every **root-to-leaf** path whose node values add up to `targetSum`, each as a list of values.

**Example**
```
root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
→ [[5,4,11,2],[5,8,4,5]]
```

**Constraints**
* `0 <= n <= 5000`
""",
    test=r"""
static PathSumII solution;

TEST(example) {
    expectEqual({{5, 4, 11, 2}, {5, 8, 4, 5}},
                solution.pathSum(TreeNode::of({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1}), 22));
}

TEST(none) { expectEqual({}, solution.pathSum(TreeNode::of({1, 2, 3}), 5)); }
""",
    versions=[
        dict(
            name='Queue with whole paths',
            idea='Go level by level and keep the path of each node.',
            approach=r"""
**Breadth-first search.** Each queue entry holds a node, its remaining sum and the path so far. Nothing has to be taken back, but every entry needs its own copy of the path. Children are added from left to right, so paths of equal length keep their order.

* Time: **O(n · h)** — one copy of a path per node; `h` is the height.
* Space: **O(n · h)** — the paths in the queue.
""",
            code=r"""
class PathSumII {
    struct Way {
        TreeNode* node;
        int left;
        std::vector<int> values;
    };

public:
    std::vector<std::vector<int>> pathSum(TreeNode* root, int targetSum) {
        std::vector<std::vector<int>> out;
        std::deque<Way> queue;
        add(queue, root, targetSum, {});
        while (!queue.empty()) {
            Way way = std::move(queue.front());
            queue.pop_front();
            TreeNode* node = way.node;
            if (node->left == nullptr && node->right == nullptr && way.left == 0) out.push_back(way.values);
            add(queue, node->left, way.left, way.values);
            add(queue, node->right, way.left, way.values);
        }
        return out;
    }

private:
    void add(std::deque<Way>& queue, TreeNode* node, int left, const std::vector<int>& before) {
        if (node == nullptr) return;
        std::vector<int> values = before;
        values.push_back(node->val);
        queue.push_back(Way{node, left - node->val, values});
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(V, t) {
  const R = A.mkTree(V), Q = [[R, t - R.val, [R]]], O = []; A.step(`Search paths from the root to a leaf with the sum ${t}.`, A.tree('tree', R)); while (Q.length) { const [x, l, P] = Q.shift(), leaf = !x.left && !x.right, o = leaf && !l; for (const c of [x.left, x.right]) if (c) Q.push([c, l - c.val, [...P, c]]); if (o) O.push(P.map(n => n.val).join('→')); A.step(leaf ? `Leaf ${x.val}: ${o ? 'nothing is left, a hit' : `${l} is left, no hit`}.` : `Node ${x.val}: ${l} is left.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(n => [n.id, o ? 'ok' : 'sel'])), [x.id]: o ? 'ok' : leaf ? 'bad' : 'cur' } }), A.arr('paths in the queue', Q.map(q => q[2].map(n => n.val).join('→')), { noIdx: true }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} path${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two paths', 'sum 22', () => run([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1], 22));
""",
        ),
        dict(
            name='DFS with backtracking',
            idea='DFS with a running path; at each leaf whose remaining sum is zero, copy the path into the answer.',
            approach=r"""
**Backtracking.** Push the node onto the path and subtract its value. At a leaf with remaining 0, record a copy. Recurse into children,
then pop the node.

* Time: **O(n · h)** — each node is visited once; copying a path costs O(h).
* Space: **O(h)** — the path and the recursion stack.
""",
            code=r"""
class PathSumII {
public:
    std::vector<std::vector<int>> pathSum(TreeNode* root, int targetSum) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        dfs(root, targetSum, path, out);
        return out;
    }

private:
    void dfs(TreeNode* n, int remaining, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        if (n == nullptr) return;
        path.push_back(n->val);
        remaining -= n->val;
        if (n->left == nullptr && n->right == nullptr && remaining == 0) out.push_back(path);
        dfs(n->left, remaining, path, out);
        dfs(n->right, remaining, path, out);
        path.pop_back();
    }
};
""",
            trace=r"""
function run(arr, target) {
  const root = A.mkTree(arr), path = [], out = [];
  (function dfs(n, rem) {
    if (!n) return;
    path.push(n); rem -= n.val;
    const leaf = !n.left && !n.right, hit = leaf && rem === 0;
    if (hit) out.push('[' + path.map(x => x.val) + ']');
    if (leaf) A.step(`Leaf ${n.val}: ${rem} remains. ${hit ? 'A match: record the path.' : 'Not a match.'}`, A.tree('tree', root, { hl: Object.fromEntries(path.map(x => [x.id, hit ? 'ok' : 'sel']).concat(hit ? [] : [[n.id, 'bad']])) }), A.arr('paths', out));
    dfs(n.left, rem); dfs(n.right, rem); path.pop();
  })(root, target);
  A.step(`${out.length} path${out.length === 1 ? '' : 's'} found.`, A.arr('paths', out, { hl: out.map((_, i) => [i, 'ok']) }));
}
A.scenario('Two paths', 'targetSum = 22', () => run([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1], 22));
""",
        ),
    ],
)
