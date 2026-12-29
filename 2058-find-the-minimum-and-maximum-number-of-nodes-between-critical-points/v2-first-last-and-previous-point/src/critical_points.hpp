#pragma once

#include <algorithm>
#include <climits>
#include <vector>

#include "list_node.hpp"

class CriticalPoints {
public:
    std::vector<int> nodesBetweenCriticalPoints(ListNode* head) {
        int first = 0, last = 0, smallest = INT_MAX;
        ListNode* node = head->next;
        for (int before = head->val, at = 1; node->next != nullptr; ++at) {
            int x = node->val, after = node->next->val;
            if (x > std::max(before, after) || x < std::min(before, after)) {
                if (first == 0) first = at;
                else smallest = std::min(smallest, at - last);
                last = at;
            }
            before = x;
            node = node->next;
        }
        return first == last ? std::vector<int>{-1, -1} : std::vector<int>{smallest, last - first};
    }
};
