#pragma once

#include <stack>

#include "container_utils.hpp"
#include "list_node.hpp"

class AddTwoNumbersII {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        std::stack<int> a;
        std::stack<int> b;
        for (ListNode* n = l1; n != nullptr; n = n->next) a.push(n->val);
        for (ListNode* n = l2; n != nullptr; n = n->next) b.push(n->val);
        ListNode* head = nullptr;
        int carry = 0;
        while (!a.empty() || !b.empty() || carry > 0) {
            int sum = carry + (a.empty() ? 0 : takeTop(a)) + (b.empty() ? 0 : takeTop(b));
            head = new ListNode(sum % 10, head);
            carry = sum / 10;
        }
        return head;
    }
};
