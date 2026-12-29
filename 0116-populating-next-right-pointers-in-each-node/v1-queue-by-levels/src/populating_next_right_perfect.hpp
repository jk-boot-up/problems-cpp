#pragma once

#include <iterator>
#include <queue>

class PopulatingNextRightPerfect {
public:
    struct Node {
        int val = 0;
        Node* left = nullptr;
        Node* right = nullptr;
        Node* next = nullptr;

        Node(int val, Node* left, Node* right) : val(val), left(left), right(right) {}
    };

    Node* connect(Node* root) {
        if (root == nullptr) return nullptr;
        std::queue<Node*> queue;
        queue.push(root);
        while (!queue.empty()) {
            for (int left = std::ssize(queue); left > 0; --left) {
                Node* node = queue.front();
                queue.pop();
                if (left > 1) node->next = queue.front();
                if (node->left != nullptr) queue.push(node->left);
                if (node->right != nullptr) queue.push(node->right);
            }
        }
        return root;
    }
};
