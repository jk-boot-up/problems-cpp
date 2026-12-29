#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class SwapNodesInList {
public:
    ListNode* swapNodes(ListNode* head, int k) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        ListNode* a = nodes[k - 1];
        ListNode* b = nodes[std::ssize(nodes) - k];
        int value = a->val;
        a->val = b->val;
        b->val = value;
        return head;
    }
};
