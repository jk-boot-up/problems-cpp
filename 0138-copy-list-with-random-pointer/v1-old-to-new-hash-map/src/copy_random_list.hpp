#pragma once

#include "my_hash_map.hpp"

class CopyRandomList {
public:
    /** List node with an extra random pointer. */
    struct Node {
        int val;
        Node* next = nullptr;
        Node* random = nullptr;

        explicit Node(int val) : val(val) {}
    };

    Node* copyRandomList(Node* head) {
        MyHashMap<Node*, Node*> copyOf;
        copyOf[nullptr] = nullptr;
        for (Node* n = head; n != nullptr; n = n->next) copyOf[n] = new Node(n->val);
        for (Node* n = head; n != nullptr; n = n->next) {
            Node* c = copyOf.at(n);
            c->next = copyOf.at(n->next);
            c->random = copyOf.at(n->random);
        }
        return copyOf.at(head);
    }
};
