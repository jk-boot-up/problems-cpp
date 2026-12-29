#pragma once

#include <iterator>
#include <stack>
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
