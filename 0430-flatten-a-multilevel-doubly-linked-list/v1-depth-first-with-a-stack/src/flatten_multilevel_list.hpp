#pragma once

#include <stack>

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
        std::stack<Node*> stack;
        if (head != nullptr) stack.push(head);
        Node* last = nullptr;
        while (!stack.empty()) {
            Node* n = stack.top();
            stack.pop();
            if (n->next != nullptr) stack.push(n->next);
            if (n->child != nullptr) stack.push(n->child);
            n->child = nullptr;
            n->prev = last;
            if (last != nullptr) last->next = n;
            last = n;
        }
        return head;
    }
};
