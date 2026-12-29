#pragma once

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
        Node* levelStart = root;
        while (levelStart != nullptr) {
            Node* dummy = new Node(0);
            Node* tail = dummy;
            for (Node* n = levelStart; n != nullptr; n = n->next) {
                if (n->left != nullptr) {
                    tail->next = n->left;
                    tail = tail->next;
                }
                if (n->right != nullptr) {
                    tail->next = n->right;
                    tail = tail->next;
                }
            }
            levelStart = dummy->next;
        }
        return root;
    }
};
