#pragma once

class PopulatingNextRightPerfect {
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
        for (Node* leftmost = root; leftmost != nullptr && leftmost->left != nullptr; leftmost = leftmost->left) {
            for (Node* n = leftmost; n != nullptr; n = n->next) {
                n->left->next = n->right;
                if (n->next != nullptr) n->right->next = n->next->left;
            }
        }
        return root;
    }
};
