#pragma once

#include "list_node.hpp"

class DeduplicateSortedList {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        for (ListNode* at = head; at != nullptr && at->next != nullptr;) {
            if (at->next->val == at->val) at->next = at->next->next;
            else at = at->next;
        }
        return head;
    }
};
