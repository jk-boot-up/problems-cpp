#pragma once

#include "list_node.hpp"

class BinaryListToInteger {
public:
    int getDecimalValue(ListNode* head) {
        int value = 0;
        for (ListNode* n = head; n != nullptr; n = n->next) value = (value << 1) | n->val;
        return value;
    }
};
