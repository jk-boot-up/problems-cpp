#pragma once

#include "list_node.hpp"

class SwapNodesInList {
public:
    ListNode* swapNodes(ListNode* head, int k) {
        ListNode* fast = head;
        for (int i = 1; i < k; ++i) fast = fast->next;
        ListNode* first = fast;
        ListNode* slow = head;
        while (fast->next != nullptr) {
            fast = fast->next;
            slow = slow->next;
        }
        int t = first->val;
        first->val = slow->val;
        slow->val = t;
        return head;
    }
};
