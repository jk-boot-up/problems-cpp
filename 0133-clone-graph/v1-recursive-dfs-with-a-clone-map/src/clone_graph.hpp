#pragma once

#include <vector>

#include "my_hash_map.hpp"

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
