#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class InsertionSortList {
public:
    ListNode* insertionSortList(ListNode* head) {
        std::vector<int> values = ListNode::toArray(head);
        for (int i = 1; i < std::ssize(values); ++i) {
            int x = values[i], j = i;
            for (; j > 0 && values[j - 1] > x; --j) values[j] = values[j - 1];
            values[j] = x;
        }
        int i = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) node->val = values[i++];
        return head;
    }
};
