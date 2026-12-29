#pragma once

#include "list_node.hpp"

class InsertionSortList {
public:
    ListNode* insertionSortList(ListNode* head) {
        ListNode* dummy = new ListNode(0);
        ListNode* prev = dummy;
        for (ListNode* cur = head; cur != nullptr;) {
            ListNode* next = cur->next;
            if (prev->val >= cur->val || prev == dummy) prev = dummy;
            while (prev->next != nullptr && prev->next->val < cur->val) prev = prev->next;
            cur->next = prev->next;
            prev->next = cur;
            cur = next;
        }
        return dummy->next;
    }
};
