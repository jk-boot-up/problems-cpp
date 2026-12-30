"""589. N-ary Tree Preorder Traversal"""

PROBLEM = dict(
    num=589,
    slug='n-ary-tree-preorder-traversal',
    title='N-ary Tree Preorder Traversal',
    diff='Easy',
    topic='Tree',
    spec=r"""
Return the preorder traversal (node, then its children left to right) of an n-ary tree.

The tree uses `NaryPreorder.Node`, which has `val` and `children`.

**Example**
```
1
├─ 3
│  ├─ 5
│  └─ 6
├─ 2
└─ 4                → [1,3,5,6,2,4]
```

**Constraints**
* `0 <= n <= 10^4`, height at most 1000
""",
    test=r"""
static NaryPreorder solution;

/* The nodes live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<NaryPreorder::Node> nodes;

static NaryPreorder::Node* n(int v, const std::vector<NaryPreorder::Node*>& kids) {
    return &nodes.emplace_back(v, kids);
}

TEST(examples) {
    expectEqual({1, 3, 5, 6, 2, 4}, solution.preorder(n(1, {n(3, {n(5, {}), n(6, {})}), n(2, {}), n(4, {})})));
    expectEqual({}, solution.preorder(nullptr));
    expectEqual({1, 2, 3, 6, 7, 11, 14, 4, 8, 12, 5, 9, 13, 10},
                solution.preorder(n(1, {n(2, {}), n(3, {n(6, {}), n(7, {n(11, {n(14, {})})})}),
                                        n(4, {n(8, {n(12, {})})}), n(5, {n(9, {n(13, {})}), n(10, {})})})));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Write the node and call the method for each child.',
            approach=r"""
**Direct translation.** The children are visited from left to right, so nothing has to be reversed.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n` for a chain.
""",
            code=r"""
class NaryPreorder {
public:
    struct Node {
        int val = 0;
        std::vector<Node*> children;

        Node(int val, const std::vector<Node*>& children) : val(val), children(children) {}
    };

    std::vector<int> preorder(Node* root) {
        std::vector<int> out;
        if (root != nullptr) visit(root, out);
        return out;
    }

private:
    void visit(Node* node, std::vector<int>& out) {
        out.push_back(node->val);
        for (Node* child : node->children) visit(child, out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), O = [], S = [], D = {}; const V = h => [A.graph('tree', N, E, { hl: { ...D, ...h } }), A.stack('open calls', S), A.arr('output', O, { noIdx: true })]; A.step('Call for the root.', V({})); const f = x => { S.push(x); O.push(x); const K = E.filter(e => e[0] === x).map(e => e[1]); A.step(K.length ? `Write ${x}, then visit ${K.join(', ')}.` : `Write ${x}, it has no children.`, V({ [x]: 'cur' })); D[x] = 'ok'; K.forEach(f); S.pop(); }; f(1); A.step('Done.', A.arr('Result', O));
}
A.scenario('Three children', '1 → (3 → 5, 6), 2, 4', () => run([[1, 3], [1, 2], [1, 4], [3, 5], [3, 6]], [[160, 30], [160, 100], [70, 100], [250, 100], [30, 170], [110, 170]]));
""",
        ),
        dict(
            name='Iterative with a stack',
            idea='Use a stack; push children in reverse so the leftmost child is processed first.',
            approach=r"""
**Explicit stack.** Pop a node, record it, then push its children from right to left so the leftmost child is on top. This avoids deep
recursion.

* Time: **O(n)** — every node is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class NaryPreorder {
public:
    struct Node {
        int val = 0;
        std::vector<Node*> children;

        Node(int val, const std::vector<Node*>& children) : val(val), children(children) {}
    };

    std::vector<int> preorder(Node* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::stack<Node*> stack;
        stack.push(root);
        while (!stack.empty()) {
            Node* n = stack.top();
            stack.pop();
            out.push_back(n->val);
            for (int i = std::ssize(n->children) - 1; i >= 0; --i) stack.push(n->children[i]);
        }
        return out;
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
  const { nodes, edges } = nary(spec), hl = {}, out = [], st = [nodes[0]];
  const kids = nd => edges.filter(e => e[0] === nd.id).map(e => nodes[e[1]]);
  A.step('Start with the root on the stack.', A.graph('tree', nodes, edges), A.stack('stack', st.map(x => x.label)));
  while (st.length) {
    const nd = st.pop(); out.push(nd.label); hl[nd.id] = 'ok';
    const ks = kids(nd); for (let i = ks.length - 1; i >= 0; i--) st.push(ks[i]);
    A.step(`Pop ${nd.label} and record it.${ks.length ? ` Push its children right to left (${ks.slice().reverse().map(k => k.label).join(', ')}) so ${ks[0].label} comes next.` : ''}`, A.graph('tree', nodes, edges, { hl: { ...hl, [nd.id]: 'cur' } }), A.stack('stack', st.map(x => x.label)), A.arr('preorder', out));
  }
  A.step(`Preorder: [${out}].`, A.arr('preorder', out));
}
A.scenario('Example', '1 → (3 → 5, 6), 2, 4', () => run({ v: 1, c: [{ v: 3, c: [{ v: 5 }, { v: 6 }] }, { v: 2 }, { v: 4 }] }));
""",
        ),
    ],
)
