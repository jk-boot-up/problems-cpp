#pragma once

#include "list_node.hpp"
#include "string_utils.hpp"

class SortList {
public:
    ListNode* sortList(ListNode* head) {
        int length = 0;
        for (ListNode* p = head; p != nullptr; p = p->next) ++length;
        ListNode* dummy = new ListNode(0, head);
        for (int size = 1; size < length; size <<= 1) {
            ListNode* tail = dummy;
            ListNode* cur = dummy->next;
            while (cur != nullptr) {
                ListNode* left = cur;
                ListNode* right = split(left, size);
                cur = split(right, size);
                tail = merge(left, right, tail);
            }
        }
        return dummy->next;
    }

private:
    /** Cuts the list after size nodes and returns the head of the rest. */
    static ListNode* split(ListNode* head, int size) {
        for (int i = 1; head != nullptr && i < size; ++i) head = head->next;
        if (head == nullptr) return nullptr;
        ListNode* rest = head->next;
        head->next = nullptr;
        return rest;
    }

    /** Merges a and b after tail and returns the new tail. */
    static ListNode* merge(ListNode* a, ListNode* b, ListNode* tail) {
        while (a != nullptr && b != nullptr) {
            if (a->val <= b->val) {
                tail->next = a;
                a = a->next;
            } else {
                tail->next = b;
                b = b->next;
            }
            tail = tail->next;
        }
        tail->next = a != nullptr ? a : b;
        while (tail->next != nullptr) tail = tail->next;
        return tail;
    }
};
