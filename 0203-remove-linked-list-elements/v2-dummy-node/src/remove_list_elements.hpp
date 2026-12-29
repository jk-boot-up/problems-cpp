#pragma once

#include "list_node.hpp"

class RemoveListElements {
public:
    ListNode* removeElements(ListNode* head, int val) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* at = dummy; at->next != nullptr;) {
            if (at->next->val == val) at->next = at->next->next;
            else at = at->next;
        }
        return dummy->next;
    }
};
