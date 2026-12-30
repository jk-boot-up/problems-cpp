"""133. Clone Graph"""

PROBLEM = dict(
    num=133,
    slug='clone-graph',
    title='Clone Graph',
    diff='Medium',
    topic='Graph General',
    spec=r"""
Given a reference to a node in a connected undirected graph, return a **deep copy** of the graph. Each node has an integer `val`
(1..n, unique) and a list of `neighbors`.

**Example**
```
Input:  adjList = [[2,4],[1,3],[2,4],[1,3]]   (a square 1-2-3-4)
Output: an identical but separate graph
```

**Constraints**
* `0 <= n <= 100`; no repeated edges or self-loops; the graph is connected.
""",
    test=r"""
static CloneGraph solution;

using Node = CloneGraph::Node;

static Node* build(const std::vector<std::vector<int>>& adj) {
    std::vector<Node*> nodes;
    for (int i = 0; i < std::ssize(adj); ++i) nodes.push_back(new Node(i + 1));
    for (int i = 0; i < std::ssize(adj); ++i) {
        for (int j : adj[i]) nodes[i]->neighbors.push_back(nodes[j - 1]);
    }
    return nodes[0];
}

/** Collects the nodes by value. */
static std::map<int, Node*> nodes(Node* start) {
    std::map<int, Node*> seen;
    std::stack<Node*> stack;
    stack.push(start);
    while (!stack.empty()) {
        Node* n = stack.top();
        stack.pop();
        if (!seen.emplace(n->val, n).second) continue;
        for (Node* neighbor : n->neighbors) stack.push(neighbor);
    }
    return seen;
}

static std::vector<int> neighborValues(const Node* n) {
    std::vector<int> values;
    for (const Node* neighbor : n->neighbors) values.push_back(neighbor->val);
    return values;
}

TEST(square) {
    Node* original = build({{2, 4}, {1, 3}, {2, 4}, {1, 3}});
    std::map<int, Node*> a = nodes(original), b = nodes(solution.cloneGraph(original));
    expectEqual(a.size(), b.size());
    for (const auto& [value, node] : a) {
        Node* copy = b.at(value);
        expectTrue(copy != node);  // the clone shares no node with the original
        expectEqual(neighborValues(node), neighborValues(copy));
        for (Node* neighbor : copy->neighbors) expectTrue(neighbor == b.at(neighbor->val));
    }
    for (const auto& [value, node] : a) delete node;
    for (const auto& [value, node] : b) delete node;
}

TEST(singleNodeAndEmpty) {
    const auto original = std::make_unique<Node>(1);
    const std::unique_ptr<Node> copy(solution.cloneGraph(original.get()));
    expectEqual(1, copy->val);
    expectTrue(solution.cloneGraph(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Recursive DFS with a clone map',
            idea='clone(node) returns the existing copy if there is one, otherwise copies the node and clones its neighbours.',
            approach=r"""
**DFS + memo map.** Register the copy in the map **before** recursing into neighbours; that is what stops cycles.

* Time: **O(V + E)** — each node is copied once and each edge followed once.
* Space: **O(V)** — the map plus the recursion stack.
""",
            code=r"""
class CloneGraph {
public:
    /** Undirected graph node. */
    struct Node {
        int val = 0;
        std::vector<Node*> neighbors;

        explicit Node(int val) : val(val) {}
    };

private:
    MyHashMap<Node*, Node*> copyOf;

public:
    Node* cloneGraph(Node* node) {
        if (node == nullptr) return nullptr;
        Node* existing = copyOf.getOrDefault(node, nullptr);
        if (existing != nullptr) return existing;
        Node* copy = new Node(node->val);
        copyOf[node] = copy;
        for (Node* nb : node->neighbors) copy->neighbors.push_back(cloneGraph(nb));
        return copy;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(adj) {
  const nodes = adj.map((_, i) => ({ id: i + 1, label: i + 1 })), edges = [];
  adj.forEach((ns, i) => ns.forEach(j => i + 1 < j && edges.push([i + 1, j])));
  const copy = new Map(), stack = [];
  (function clone(v) {
    if (copy.has(v)) { A.step(`${v} is already in the map. Reuse ${v}' instead of recursing again.`, A.graph('original', nodes, edges, { hl: Object.fromEntries([...copy.keys()].map(k => [k, k === v ? 'alt' : 'ok'])) }), A.stack('call stack', stack)); return; }
    copy.set(v, v + "'"); stack.push(`clone(${v})`);
    A.step(`clone(${v}): create ${v}' and store it in the map before visiting the neighbours.`, A.graph('original', nodes, edges, { hl: Object.fromEntries([...copy.keys()].map(k => [k, k === v ? 'cur' : 'ok'])) }), A.hashTable('original → copy', copy), A.stack('call stack', stack));
    adj[v - 1].forEach(clone);
    stack.pop();
  })(1);
  A.step('All nodes are cloned.', A.hashTable('original → copy', copy));
}
A.scenario('Square graph', 'adjList = [[2,4],[1,3],[2,4],[1,3]]', () => run([[2, 4], [1, 3], [2, 4], [1, 3]]));
""",
        ),
        dict(
            name='BFS with a clone map',
            idea='Map every original node to its copy the first time you see it; the map also stops cycles from looping forever.',
            approach=r"""
**BFS + `MyHashMap<original, copy>`.** Copy the start node and enqueue it. For each dequeued node, look at its neighbours: create a copy
the first time a neighbour is seen (and enqueue it), then add the neighbour's copy to the current copy's neighbour list.

* Time: **O(V + E)** — each node and edge is processed once.
* Space: **O(V)** — the map and the queue.
""",
            code=r"""
class CloneGraph {
public:
    /** Undirected graph node. */
    struct Node {
        int val = 0;
        std::vector<Node*> neighbors;

        explicit Node(int val) : val(val) {}
    };

    Node* cloneGraph(Node* node) {
        if (node == nullptr) return nullptr;
        MyHashMap<Node*, Node*> copyOf;
        copyOf[node] = new Node(node->val);
        std::queue<Node*> queue;
        queue.push(node);
        while (!queue.empty()) {
            Node* cur = queue.front();
            queue.pop();
            for (Node* nb : cur->neighbors) {
                if (!copyOf.contains(nb)) {
                    copyOf[nb] = new Node(nb->val);
                    queue.push(nb);
                }
                copyOf.at(cur)->neighbors.push_back(copyOf.at(nb));
            }
        }
        return copyOf.getOrDefault(node, nullptr);
    }
};
""",
            trace=r"""
function run(adj) {
  const N = adj.length, nodes = adj.map((_, i) => ({ id: i + 1, label: i + 1 }));
  const edges = []; adj.forEach((ns, i) => ns.forEach(j => i + 1 < j && edges.push([i + 1, j])));
  const copy = new Map(), copyEdges = [], q = [1];
  copy.set(1, "1'");
  const view = (cur, msg) => A.step(msg, A.graph('original', nodes, edges, { hl: Object.fromEntries([...copy.keys()].map(k => [k, k === cur ? 'cur' : 'ok'])) }), A.graph('copy', [...copy.keys()].map(k => ({ id: k, label: k + "'" })), copyEdges.map(([a, b]) => [a, b])), A.hashTable('original → copy', copy), A.arr('queue', q));
  view(1, "Copy node 1 and put it in the map. The map tells us whether a node has already been copied.");
  while (q.length) {
    const cur = q.shift();
    for (const nb of adj[cur - 1]) {
      const fresh = !copy.has(nb);
      if (fresh) { copy.set(nb, nb + "'"); q.push(nb); }
      if (!copyEdges.some(([a, b]) => (a === nb && b === cur))) copyEdges.push([cur, nb]);
      view(cur, fresh ? `Neighbour ${nb} of ${cur} has no copy yet: create ${nb}' and queue it. Link ${cur}' to ${nb}'.` : `Neighbour ${nb} already has a copy (found in the map). Just link ${cur}' to ${nb}'.`);
    }
  }
  A.step('The queue is empty. Every node and edge has been copied exactly once.', A.graph('copy', [...copy.keys()].map(k => ({ id: k, label: k + "'" })), copyEdges, { hl: Object.fromEntries([...copy.keys()].map(k => [k, 'ok'])) }));
}
A.scenario('Square graph', 'adjList = [[2,4],[1,3],[2,4],[1,3]]', () => run([[2, 4], [1, 3], [2, 4], [1, 3]]));
""",
        ),
    ],
)
