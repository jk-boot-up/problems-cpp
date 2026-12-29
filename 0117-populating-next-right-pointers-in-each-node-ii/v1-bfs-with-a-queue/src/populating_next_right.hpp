#pragma once

#include <iterator>
#include <queue>

class PopulatingNextRight {
public:
    /** Tree node with a next pointer. */
    struct Node {
        int val = 0;
        Node* left = nullptr;
        Node* right = nullptr;
        Node* next = nullptr;

        explicit Node(int val) : val(val) {}

        Node(int val, Node* left, Node* right) : val(val), left(left), right(right) {}
    };

    Node* connect(Node* root) {
        if (root == nullptr) return nullptr;
        std::queue<Node*> queue;
        queue.push(root);
        while (!queue.empty()) {
            Node* prev = nullptr;
            for (int size = std::ssize(queue); size > 0; --size) {
                Node* n = queue.front();
                queue.pop();
                if (prev != nullptr) prev->next = n;
                prev = n;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return root;
    }
};
