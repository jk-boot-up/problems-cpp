#pragma once

#include "list_node.hpp"

class DeleteNode {
public:
    void deleteNode(ListNode* node) {
        node->val = node->next->val;
        node->next = node->next->next;
    }
};
