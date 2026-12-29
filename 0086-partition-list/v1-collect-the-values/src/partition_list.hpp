#pragma once

#include <vector>

#include "list_node.hpp"

class PartitionList {
public:
    ListNode* partition(ListNode* head, int x) {
        std::vector<int> values;
        for (ListNode* node = head; node != nullptr; node = node->next)
            if (node->val < x) values.push_back(node->val);
        for (ListNode* node = head; node != nullptr; node = node->next)
            if (node->val >= x) values.push_back(node->val);
        int i = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) node->val = values[i++];
        return head;
    }
};
