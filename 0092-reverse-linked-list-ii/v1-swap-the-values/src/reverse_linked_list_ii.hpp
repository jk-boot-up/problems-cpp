#pragma once

#include <vector>

#include "list_node.hpp"

class ReverseLinkedListII {
public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        for (int i = left - 1, j = right - 1; i < j; ++i, --j) {
            int t = nodes[i]->val;
            nodes[i]->val = nodes[j]->val;
            nodes[j]->val = t;
        }
        return head;
    }
};
