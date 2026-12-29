#pragma once

#include <algorithm>

#include "list_node.hpp"

class MaximumTwinSum {
public:
    int pairSum(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* prev = nullptr;
        while (slow != nullptr) {
            ListNode* next = slow->next;
            slow->next = prev;
            prev = slow;
            slow = next;
        }
        int best = 0;
        for (ListNode *a = head, *b = prev; b != nullptr; a = a->next, b = b->next)
            best = std::max(best, a->val + b->val);
        return best;
    }
};
