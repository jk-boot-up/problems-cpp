#pragma once

#include "list_node.hpp"

class DeleteMiddleNode {
public:
    ListNode* deleteMiddle(ListNode* head) {
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        if (n == 1) return nullptr;
        ListNode* before = head;
        for (int i = 1; i < n / 2; ++i) before = before->next;
        before->next = before->next->next;
        return head;
    }
};
