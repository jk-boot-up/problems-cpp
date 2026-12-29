#pragma once

#include "list_node.hpp"

class AddTwoNumbersII {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* a = reverse(l1);
        ListNode* b = reverse(l2);
        ListNode* result = nullptr;
        int carry = 0;
        while (a != nullptr || b != nullptr || carry > 0) {
            if (a != nullptr) {
                carry += a->val;
                a = a->next;
            }
            if (b != nullptr) {
                carry += b->val;
                b = b->next;
            }
            result = new ListNode(carry % 10, result);
            carry /= 10;
        }
        return result;
    }

private:
    ListNode* reverse(ListNode* node) {
        ListNode* before = nullptr;
        while (node != nullptr) {
            ListNode* next = node->next;
            node->next = before;
            before = node;
            node = next;
        }
        return before;
    }
};
