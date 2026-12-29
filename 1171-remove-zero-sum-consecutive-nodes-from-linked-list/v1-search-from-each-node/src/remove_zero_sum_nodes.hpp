#pragma once

#include "list_node.hpp"

class RemoveZeroSumNodes {
public:
    ListNode* removeZeroSumSublists(ListNode* head) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* before = dummy; before != nullptr; before = before->next) {
            int sum = 0;
            for (ListNode* n = before->next; n != nullptr; n = n->next) {
                sum += n->val;
                if (sum == 0) before->next = n->next;
            }
        }
        return dummy->next;
    }
};
