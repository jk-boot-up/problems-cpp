#pragma once

#include <iterator>
#include <queue>
#include <vector>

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
