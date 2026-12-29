#pragma once

#include <vector>

class NaryPreorder {
public:
    struct Node {
        int val = 0;
        std::vector<Node*> children;

        Node(int val, const std::vector<Node*>& children) : val(val) { this->children = children; }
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
