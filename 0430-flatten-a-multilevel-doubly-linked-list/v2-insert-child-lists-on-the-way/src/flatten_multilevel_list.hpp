#pragma once

class FlattenMultilevelList {
public:
    struct Node {
        int val = 0;
        Node* prev = nullptr;
        Node* next = nullptr;
        Node* child = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* flatten(Node* head) {
        for (Node* at = head; at != nullptr; at = at->next) {
            if (at->child == nullptr) continue;
            Node* tail = at->child;
            while (tail->next != nullptr) tail = tail->next;
            tail->next = at->next;
            if (at->next != nullptr) at->next->prev = tail;
            at->next = at->child;
            at->child->prev = at;
            at->child = nullptr;
        }
        return head;
    }
};
