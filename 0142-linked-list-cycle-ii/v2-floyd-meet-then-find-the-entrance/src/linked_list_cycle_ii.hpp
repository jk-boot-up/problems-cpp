#pragma once

#include "list_node.hpp"

class LinkedListCycleII {
public:
    ListNode* detectCycle(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                for (ListNode* p = head;; p = p->next, slow = slow->next) {
                    if (p == slow) return p;
                }
            }
        }
        return nullptr;
    }
};
