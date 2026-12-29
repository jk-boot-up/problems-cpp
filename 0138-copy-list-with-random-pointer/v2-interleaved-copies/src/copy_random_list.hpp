#pragma once

class CopyRandomList {
public:
    /** List node with an extra random pointer. */
    struct Node {
        int val = 0;
        Node* next = nullptr;
        Node* random = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* copyRandomList(Node* head) {
        for (Node* n = head; n != nullptr; n = n->next->next) {
            Node* copy = new Node(n->val);
            copy->next = n->next;
            n->next = copy;
        }
        for (Node* n = head; n != nullptr; n = n->next->next) {
            n->next->random = n->random == nullptr ? nullptr : n->random->next;
        }
        Node* dummy = new Node(0);
        Node* tail = dummy;
        for (Node* n = head; n != nullptr; n = n->next) {
            tail->next = n->next;
            tail = tail->next;
            n->next = tail->next;
        }
        return dummy->next;
    }
};
