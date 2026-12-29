#pragma once

#include <vector>

#include "list_node.hpp"
#include "my_hash_set.hpp"

class DeleteNodesInArray {
public:
    ListNode* modifiedList(const std::vector<int>& nums, ListNode* head) {
        MyHashSet<int> remove;
        for (int x : nums) remove.insert(x);
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* node = dummy; node->next != nullptr;) {
            if (remove.contains(node->next->val)) node->next = node->next->next;
            else node = node->next;
        }
        return dummy->next;
    }
};
