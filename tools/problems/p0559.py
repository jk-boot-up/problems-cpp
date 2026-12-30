"""559. Maximum Depth of N-ary Tree"""

PROBLEM = dict(
    num=559,
    slug='maximum-depth-of-n-ary-tree',
    title='Maximum Depth of N-ary Tree',
    diff='Easy',
    topic='Tree',
    spec=r"""
Return the maximum depth (number of nodes on the longest root-to-leaf path) of an n-ary tree.

The tree uses `NaryMaxDepth.Node`, which has `val` and `children`.

**Example**
```
1 → (3 → 5, 6), 2, 4   → 3
```

**Constraints**
* `0 <= n <= 10^4`, height at most 1000
""",
    test=r"""
static NaryMaxDepth solution;

/* The nodes live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<NaryMaxDepth::Node> nodes;

static NaryMaxDepth::Node* n(int v, const std::vector<NaryMaxDepth::Node*>& kids) {
    return &nodes.emplace_back(v, kids);
}

TEST(examples) {
    expectEqual(3, solution.maxDepth(n(1, {n(3, {n(5, {}), n(6, {})}), n(2, {}), n(4, {})})));
    expectEqual(0, solution.maxDepth(nullptr));
    expectEqual(1, solution.maxDepth(n(1, {})));
    expectEqual(5, solution.maxDepth(n(1, {n(2, {}), n(3, {n(6, {}), n(7, {n(11, {n(14, {})})})}),
                                           n(4, {n(8, {n(12, {})})}), n(5, {n(9, {n(13, {})}), n(10, {})})})));
}
""",
    versions=[
        dict(
            name='Recursive depth',
            idea='The depth of a node is one more than the deepest of its children.',
            approach=r"""
**Recursion.** An empty tree has depth 0. Otherwise the depth is `1 + max(depth(child))` over the children (0 if there are none).

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class NaryMaxDepth {
public:
    struct Node {
        int val = 0;
        std::vector<Node*> children;

        Node(int val, const std::vector<Node*>& children) : val(val), children(children) {}
    };

    int maxDepth(Node* root) {
        if (root == nullptr) return 0;
        int deepest = 0;
        for (Node* child : root->children) deepest = std::max(deepest, maxDepth(child));
        return deepest + 1;
    }
};
""",
            trace=r"""
function nary(spec) {
  const nodes = [], edges = []; let slot = 0, id = 0;
  (function place(t, d, parent) {
    const me = id++, node = { id: me, label: t.v, depth: d };
    nodes.push(node);
    if (parent !== null) edges.push([parent, me]);
    const kids = (t.c || []).map(k => place(k, d + 1, me));
    node.x = kids.length ? (kids[0].x + kids[kids.length - 1].x) / 2 : 40 + 60 * slot++;
    node.y = 40 + 70 * d;
    node.spec = t;
    return node;
  })(spec, 0, null);
  return { nodes, edges };
}

function run(spec) {
  const { nodes, edges } = nary(spec), hl = {}, depth = {};
  const kids = nd => edges.filter(e => e[0] === nd.id).map(e => nodes[e[1]]);
  A.step('Each node reports 1 + the deepest child. Leaves report 1.', A.graph('tree', nodes, edges));
  (function go(nd) {
    const ks = kids(nd); ks.forEach(go);
    depth[nd.id] = 1 + Math.max(0, ...ks.map(k => depth[k.id])); hl[nd.id] = 'ok';
    A.step(ks.length ? `${nd.label}: deepest child depth ${depth[nd.id] - 1}, so depth ${depth[nd.id]}.` : `${nd.label} is a leaf: depth 1.`, A.graph('tree', nodes.map(x => ({ ...x, label: depth[x.id] ? `${x.label}:${depth[x.id]}` : x.label })), edges, { hl: { ...hl, [nd.id]: 'cur' } }));
  })(nodes[0]);
  A.step(`Maximum depth: ${depth[0]}.`, A.text('Result', depth[0], 'ok'));
}
A.scenario('Example', '1 → (3 → 5, 6), 2, 4', () => run({ v: 1, c: [{ v: 3, c: [{ v: 5 }, { v: 6 }] }, { v: 2 }, { v: 4 }] }));
""",
        ),
        dict(
            name='Level by level',
            idea='Count how often the search goes one level down.',
            approach=r"""
**Breadth-first search.** The queue contains exactly one level at the beginning of each round. This avoids deep recursion for long chains.

* Time: **O(n)** — every node enters the queue once.
* Space: **O(w)** — the widest level; up to `n`.
""",
            code=r"""
class NaryMaxDepth {
public:
    struct Node {
        int val = 0;
        std::vector<Node*> children;

        Node(int val, const std::vector<Node*>& children) : val(val), children(children) {}
    };

    int maxDepth(Node* root) {
        if (root == nullptr) return 0;
        std::queue<Node*> queue;
        queue.push(root);
        int depth = 0;
        while (!queue.empty()) {
            ++depth;
            for (int i = std::ssize(queue); i > 0; --i) {
                Node* node = queue.front();
                queue.pop();
                for (Node* child : node->children) queue.push(child);
            }
        }
        return depth;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })); let Q = [1], d = 0; const D = {}; A.step('The queue contains the root.', A.graph('tree', N, E), A.arr('queue', Q, { noIdx: true })); while (Q.length) { d++; const L = Q; Q = L.flatMap(x => E.filter(e => e[0] === x).map(e => e[1])); A.step(`Level ${d}: ${L.join(', ')}. ${Q.length ? `The next level has ${Q.length} node${Q.length > 1 ? 's' : ''}` : 'No further level'}.`, A.graph('tree', N, E, { hl: { ...D, ...Object.fromEntries(L.map(x => [x, 'cur'])) } }), A.arr('queue', Q, { noIdx: true }), A.vars({ depth: d })); L.forEach(x => (D[x] = 'ok')); } A.step(`${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Three levels', '1 → (3 → 5, 6), 2, 4', () => run([[1, 3], [1, 2], [1, 4], [3, 5], [3, 6]], [[160, 30], [160, 100], [70, 100], [250, 100], [30, 170], [110, 170]]));
A.scenario('Chain', '1 → 2 → 3 → 4', () => run([[1, 2], [2, 3], [3, 4]], [[50, 100], [130, 100], [210, 100], [290, 100]]));
""",
        ),
    ],
)
