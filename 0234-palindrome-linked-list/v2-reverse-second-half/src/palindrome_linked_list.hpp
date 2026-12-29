#pragma once

#include "list_node.hpp"

class PalindromeLinkedList {
public:
    bool isPalindrome(ListNode* head) {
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
        for (ListNode *a = head, *b = prev; b != nullptr; a = a->next, b = b->next) {
            if (a->val != b->val) return false;
        }
        return true;
    }
};
