#pragma once

#include "list_node.hpp"

class RemoveDuplicatesListII {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* prev = dummy;
        ListNode* cur = head;
        while (cur != nullptr) {
            if (cur->next != nullptr && cur->next->val == cur->val) {
                int dup = cur->val;
                while (cur != nullptr && cur->val == dup) cur = cur->next;
                prev->next = cur;
            } else {
                prev = cur;
                cur = cur->next;
            }
        }
        return dummy->next;
    }
};
