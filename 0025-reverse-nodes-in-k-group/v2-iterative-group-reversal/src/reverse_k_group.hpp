#pragma once

#include "list_node.hpp"

class ReverseKGroup {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* groupPrev = dummy;
        while (true) {
            ListNode* kth = groupPrev;
            for (int i = 0; i < k && kth != nullptr; ++i) kth = kth->next;
            if (kth == nullptr) break;
            ListNode* groupNext = kth->next;
            ListNode* prev = groupNext;
            ListNode* cur = groupPrev->next;
            while (cur != groupNext) {
                ListNode* next = cur->next;
                cur->next = prev;
                prev = cur;
                cur = next;
            }
            ListNode* oldHead = groupPrev->next;
            groupPrev->next = kth;
            groupPrev = oldHead;
        }
        return dummy->next;
    }
};
