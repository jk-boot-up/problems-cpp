#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "list_node.hpp"

class SplitListToParts {
public:
    std::vector<ListNode*> splitListToParts(ListNode* head, int k) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        int n = std::ssize(nodes);
        std::vector<ListNode*> parts(k);
        for (int i = 0; i < k; ++i) {
            int start = i * (n / k) + std::min(i, n % k);
            if (start >= n) break;
            parts[i] = nodes[start];
            if (start > 0) nodes[start - 1]->next = nullptr;
        }
        return parts;
    }
};
