#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "list_node.hpp"

class ReverseEvenLengthGroups {
public:
    ListNode* reverseEvenLengthGroups(ListNode* head) {
        std::vector<int> values;
        for (ListNode* n = head; n != nullptr; n = n->next) values.push_back(n->val);
        for (int from = 0, size = 1; from < std::ssize(values); from += size++) {
            int to = std::min(from + size, static_cast<int>(values.size()));
            if ((to - from) % 2 == 0) std::reverse(values.begin() + from, values.begin() + to);
        }
        int i = 0;
        for (ListNode* n = head; n != nullptr; n = n->next) n->val = values[i++];
        return head;
    }
};
