#pragma once

#include <algorithm>
#include <vector>

class NaryMaxDepth {
public:
    struct Node {
        int val = 0;
        std::vector<Node*> children;

        Node(int val, const std::vector<Node*>& children) : val(val) { this->children = children; }
    };

    int maxDepth(Node* root) {
        if (root == nullptr) return 0;
        int deepest = 0;
        for (Node* child : root->children) deepest = std::max(deepest, maxDepth(child));
        return deepest + 1;
    }
};
