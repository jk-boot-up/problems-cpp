#pragma once

#include "list_node.hpp"

class DeleteNode {
public:
    void deleteNode(ListNode* node) {
        while (true) {
            node->val = node->next->val;
            if (node->next->next == nullptr) break;
            node = node->next;
        }
        node->next = nullptr;
    }
};
