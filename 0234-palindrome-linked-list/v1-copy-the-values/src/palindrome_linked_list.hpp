#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class PalindromeLinkedList {
public:
    bool isPalindrome(ListNode* head) {
        std::vector<int> values;
        for (ListNode* node = head; node != nullptr; node = node->next) values.push_back(node->val);
        for (int i = 0, j = std::ssize(values) - 1; i < j; ++i, --j)
            if (values[i] != values[j]) return false;
        return true;
    }
};
