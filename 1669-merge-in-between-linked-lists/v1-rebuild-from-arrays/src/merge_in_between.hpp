#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class MergeInBetween {
public:
    ListNode* mergeInBetween(ListNode* list1, int a, int b, ListNode* list2) {
        std::vector<int> values;
        int i = 0;
        for (ListNode* n = list1; n != nullptr; n = n->next, ++i) {
            if (i == a)
                for (ListNode* m = list2; m != nullptr; m = m->next) values.push_back(m->val);
            if (i < a || i > b) values.push_back(n->val);
        }
        ListNode* head = nullptr;
        for (int k = std::ssize(values) - 1; k >= 0; --k) {
            ListNode* n = new ListNode(values[k]);
            n->next = head;
            head = n;
        }
        return head;
    }
};
