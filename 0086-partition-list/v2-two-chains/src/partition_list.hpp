#pragma once

#include "list_node.hpp"

class PartitionList {
public:
    ListNode* partition(ListNode* head, int x) {
        ListNode* lessHead = new ListNode(0);
        ListNode* restHead = new ListNode(0);
        ListNode* less = lessHead;
        ListNode* rest = restHead;
        for (ListNode* n = head; n != nullptr; n = n->next) {
            if (n->val < x) {
                less->next = n;
                less = n;
            } else {
                rest->next = n;
                rest = n;
            }
        }
        rest->next = nullptr;
        less->next = restHead->next;
        return lessHead->next;
    }
};
