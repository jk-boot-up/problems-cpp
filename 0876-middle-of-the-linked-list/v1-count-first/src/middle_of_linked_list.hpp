#pragma once

#include "list_node.hpp"

class MiddleOfLinkedList {
public:
    ListNode* middleNode(ListNode* head) {
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        ListNode* middle = head;
        for (int i = 0; i < n / 2; ++i) middle = middle->next;
        return middle;
    }
};
