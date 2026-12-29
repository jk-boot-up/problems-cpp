#pragma once

#include <string>

#include "list_node.hpp"

class BinaryListToInteger {
public:
    int getDecimalValue(ListNode* head) {
        std::string bits;
        for (ListNode* n = head; n != nullptr; n = n->next) bits += std::to_string(n->val);
        return std::stoi(bits, nullptr, 2);
    }
};
