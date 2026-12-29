"""863. All Nodes Distance K in Binary Tree"""

PROBLEM = dict(
    num=863,
    slug='all-nodes-distance-k-in-binary-tree',
    title='All Nodes Distance K in Binary Tree',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
Given the root of a binary tree, a `target` node in it and an integer `k`, return the values of all nodes exactly `k` edges away from
`target`, in any order.

**Example**
```
root = [3,5,1,6,2,0,8,null,null,7,4], target = 5, k = 2 → [7,4,1]
root = [1], target = 1, k = 3 → []
```

**Constraints**
* `1 <= n <= 500`, unique values, `0 <= k <= 1000`
""",
    test=r"""
static DistanceK solution;

static TreeNode* find(TreeNode* n, int v) {
    if (n == nullptr || n->val == v) return n;
    TreeNode* l = find(n->left, v);
    return l != nullptr ? l : find(n->right, v);
}

static std::vector<int> run(TreeNode* root, int target, int k) {
    std::vector<int> out = solution.distanceK(root, find(root, target), k);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    TreeNode* root = TreeNode::of({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    expectEqual({1, 4, 7}, run(root, 5, 2));
    expectEqual({5}, run(root, 5, 0));
    expectEqual({0, 2, 6, 8}, run(root, 3, 2));
    expectEqual({}, run(TreeNode::of({1}), 1, 3));
    expectEqual({1}, run(root, 7, 4));
}
""",
    versions=[
        dict(
            name='Recursion with distances',
            idea='Go down from the target, and from each ancestor to its other side.',
            approach=r"""
**Without a parent map.** `search` returns the distance from a node to the target, or -1 if the target is not below it. At an ancestor with distance `d`, the nodes on the other side at depth `k - d - 1` belong to the result. The nodes below the target at depth `k` are found directly. The hits are sorted at the end so that the output has a fixed order.

* Time: **O(n)** — each node is visited at most twice, plus sorting the hits.
* Space: **O(n)** — recursion depth up to the height.
""",
            code=r"""
class DistanceK {
    std::vector<int> found;

public:
    std::vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        found = {};
        search(root, target, k);
        std::sort(found.begin(), found.end());
        return found;
    }

private:
    int search(TreeNode* node, TreeNode* target, int k) {
        if (node == nullptr) return -1;
        if (node == target) {
            collect(node, k);
            return 0;
        }
        int left = search(node->left, target, k);
        int right = left >= 0 ? -1 : search(node->right, target, k);
        if (left < 0 && right < 0) return -1;
        int distance = std::max(left, right) + 1;
        if (distance == k) found.push_back(node->val);
        else collect(left >= 0 ? node->right : node->left, k - distance - 1);
        return distance;
    }

    void collect(TreeNode* node, int depth) {
        if (node == nullptr || depth < 0) return;
        if (depth == 0) found.push_back(node->val);
        collect(node->left, depth - 1);
        collect(node->right, depth - 1);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V, t, k) {
  const R = A.mkTree(V), F = [], H = {}; const T = (h, ...x) => [A.tree('tree', R, { hl: { ...H, ...h } }), A.arr('found', F, { noIdx: true }), ...x]; A.step(`Search the target ${t}.`, T({})); const c = (x, d) => { if (!x || d < 0) return []; if (!d) { F.push(x.val); H[x.id] = 'ok'; return [x.val]; } return [...c(x.left, d - 1), ...c(x.right, d - 1)]; }; const f = x => { if (!x) return -1; if (x.val === t) { H[x.id] = 'alt'; const g = c(x, k); if (!k) H[x.id] = 'ok'; A.step(`Target found. ${g.length ? `${k} below it: ${g.join(' and ')}` : `Nothing lies ${k} below it`}.`, T({})); return 0; } A.step(`${x.val} is not the target.`, T({ [x.id]: 'cur' })); const l = f(x.left), r = l >= 0 ? -1 : f(x.right); if (l < 0 && r < 0) return -1; const d = Math.max(l, r) + 1; if (d === k) { F.push(x.val); H[x.id] = 'ok'; A.step(`${x.val} has distance ${d}: a hit.`, T({})); } else { const g = c(l >= 0 ? x.right : x.left, k - d - 1); A.step(d > k ? `${x.val} has distance ${d}: too far away.` : `${x.val} has distance ${d}, go ${k - d} down on the other side: ${g.length ? g.join(' and ') : 'nothing'}.`, T({ [x.id]: 'cur' })); } return d; }; f(R); F.sort((a, b) => a - b); A.step('Sort the hits.', A.arr('Result', F, { noIdx: true }));
}
A.scenario('Hits above and below', 'target 5, k = 2', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 2));
A.scenario('Target is a leaf', 'target 7, k = 3', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 7, 3));
""",
        ),
        dict(
            name='Parent map + BFS',
            idea="Record each node's parent, then the tree is an undirected graph; BFS k steps from the target.",
            approach=r"""
**Make it a graph.** One DFS stores each node's parent in a `MyHashMap` (keyed by node identity). Now every node has up to three
neighbours: left, right and parent. Run BFS from `target` for `k` levels, with a visited set so no node is used twice; the last level is
the answer.

* Time: **O(n)** — one pass for the parents and one search, each visiting a node once.
* Space: **O(n)** — the parent map, visited set and queue.
""",
            code=r"""
class DistanceK {
public:
    std::vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        MyHashMap<TreeNode*, TreeNode*> parent;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            for (TreeNode* c : {n->left, n->right}) {
                if (c != nullptr) {
                    parent[c] = n;
                    stack.push(c);
                }
            }
        }
        MyHashSet<TreeNode*> seen;
        std::deque<TreeNode*> queue = {target};
        seen.insert(target);
        for (int d = 0; d < k && !queue.empty(); ++d) {
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop_front();
                for (TreeNode* m : {n->left, n->right, parent.getOrDefault(n, nullptr)}) {
                    if (m != nullptr && seen.insert(m)) queue.push_back(m);
                }
            }
        }
        std::vector<int> out;
        for (TreeNode* n : queue) out.push_back(n->val);
        return out;
    }
};
""",
            trace=r"""
function run(arr, targetVal, k) {
  const root = A.mkTree(arr), parent = new Map(), all = [];
  (function walk(n, p) { if (!n) return; all.push(n); if (p) parent.set(n, p); walk(n.left, n); walk(n.right, n); })(root, null);
  const target = all.find(n => n.val === targetVal);
  A.step('First record every node\'s parent, so we can also walk upward.', A.tree('tree', root), A.map('child → parent', Object.fromEntries([...parent].map(([c, p]) => [c.val, p.val]))));
  const seen = new Set([target]), hl = { [target.id]: 'cur' }; let q = [target];
  A.step(`Start the BFS at the target, ${targetVal}.`, A.tree('tree', root, { hl }), A.vars({ distance: 0 }));
  for (let d = 1; d <= k && q.length; d++) {
    const next = [];
    q.forEach(n => [n.left, n.right, parent.get(n)].forEach(m => { if (m && !seen.has(m)) { seen.add(m); next.push(m); } }));
    q.forEach(n => (hl[n.id] = 'dim')); next.forEach(n => (hl[n.id] = d === k ? 'ok' : 'cur'));
    A.step(`Distance ${d}: ${next.length ? next.map(n => n.val).join(', ') : 'nothing new'} (children and parents of the last level).`, A.tree('tree', root, { hl }), A.vars({ distance: d }));
    q = next;
  }
  A.step(`Nodes at distance ${k}: [${q.map(n => n.val)}].`, A.text('Result', `[${q.map(n => n.val)}]`, 'ok'));
}
A.scenario('Example', 'target 5, k = 2', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 2));
""",
        ),
    ],
)
