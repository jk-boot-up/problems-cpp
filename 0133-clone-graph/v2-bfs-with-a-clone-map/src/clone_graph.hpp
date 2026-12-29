#pragma once

#include <queue>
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
