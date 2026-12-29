#pragma once

#include "list_node.hpp"
#include "my_hash_map.hpp"

class RemoveDuplicatesListII {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        MyHashMap<int, int> count;
        for (ListNode* node = head; node != nullptr; node = node->next) ++count[node->val];
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        for (ListNode* node = head; node != nullptr; node = node->next) {
            if (count.at(node->val) > 1) continue;
            tail->next = node;
            tail = node;
        }
        tail->next = nullptr;
        return dummy->next;
    }
};
