#pragma once

#include <vector>

#include "list_node.hpp"

class DeleteNodesInArray {
public:
    ListNode* modifiedList(const std::vector<int>& nums, ListNode* head) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* node = dummy; node->next != nullptr;) {
            bool found = false;
            for (int x : nums) found |= x == node->next->val;
            if (found) node->next = node->next->next;
            else node = node->next;
        }
        return dummy->next;
    }
};
