#pragma once

#include "list_node.hpp"

class RotateList {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;
        int n = 1;
        ListNode* tail = head;
        while (tail->next != nullptr) {
            tail = tail->next;
            ++n;
        }
        tail->next = head;
        ListNode* newTail = head;
        for (int i = 0; i < n - k % n - 1; ++i) newTail = newTail->next;
        ListNode* newHead = newTail->next;
        newTail->next = nullptr;
        return newHead;
    }
};
