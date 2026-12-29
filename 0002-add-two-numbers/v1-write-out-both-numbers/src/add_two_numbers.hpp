#pragma once

#include <algorithm>
#include <iterator>
#include <string>

#include "list_node.hpp"

class AddTwoNumbers {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* head = nullptr;
        for (char c : add(number(l1), number(l2))) {
            auto* node = new ListNode(c - '0');
            node->next = head;
            head = node;
        }
        return head;
    }

private:
    /** The decimal text of the number: the list stores its lowest digit first. */
    std::string number(const ListNode* list) {
        std::string digits;
        for (; list != nullptr; list = list->next) digits += std::to_string(list->val);
        std::reverse(digits.begin(), digits.end());
        return digits;
    }

    /** Adds two decimal numbers of any length; C++ has no built-in big integer. */
    std::string add(const std::string& a, const std::string& b) {
        std::string sum;
        int carry = 0;
        for (int i = std::ssize(a) - 1, j = std::ssize(b) - 1; i >= 0 || j >= 0 || carry > 0; --i, --j) {
            int digit = carry + (i >= 0 ? a[i] - '0' : 0) + (j >= 0 ? b[j] - '0' : 0);
            sum += static_cast<char>('0' + digit % 10);
            carry = digit / 10;
        }
        std::reverse(sum.begin(), sum.end());
        return sum;
    }
};
