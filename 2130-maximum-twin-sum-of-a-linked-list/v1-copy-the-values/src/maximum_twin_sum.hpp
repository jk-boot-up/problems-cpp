#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "list_node.hpp"

class MaximumTwinSum {
public:
    int pairSum(ListNode* head) {
        std::vector<int> values;
        for (ListNode* node = head; node != nullptr; node = node->next) values.push_back(node->val);
        int best = 0;
        for (int i = 0, j = std::ssize(values) - 1; i < j; ++i, --j) best = std::max(best, values[i] + values[j]);
        return best;
    }
};
