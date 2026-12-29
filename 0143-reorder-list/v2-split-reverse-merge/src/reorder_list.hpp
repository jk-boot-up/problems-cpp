#pragma once

#include "list_node.hpp"

class ReorderList {
public:
    void reorderList(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast->next != nullptr && fast->next->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* second = nullptr;
        ListNode* cur = slow->next;
        slow->next = nullptr;
        while (cur != nullptr) {
            ListNode* next = cur->next;
            cur->next = second;
            second = cur;
            cur = next;
        }
        for (ListNode* first = head; second != nullptr;) {
            ListNode* n1 = first->next;
            ListNode* n2 = second->next;
            first->next = second;
            second->next = n1;
            first = n1;
            second = n2;
        }
    }
};
