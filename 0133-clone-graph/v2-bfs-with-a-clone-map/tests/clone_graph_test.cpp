#include "../src/clone_graph.hpp"

#include <iterator>
#include <map>
#include <memory>
#include <stack>
#include <vector>

#include "check.hpp"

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
