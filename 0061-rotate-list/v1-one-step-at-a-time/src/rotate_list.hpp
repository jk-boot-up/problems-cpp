#pragma once

#include "list_node.hpp"

class RotateList {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        for (int round = k % n; round > 0; --round) {
            ListNode* beforeLast = head;
            while (beforeLast->next->next != nullptr) beforeLast = beforeLast->next;
            ListNode* last = beforeLast->next;
            beforeLast->next = nullptr;
            last->next = head;
            head = last;
        }
        return head;
    }
};
