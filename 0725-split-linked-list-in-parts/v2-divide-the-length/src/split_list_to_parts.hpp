#pragma once

#include <vector>

#include "list_node.hpp"

class SplitListToParts {
public:
    std::vector<ListNode*> splitListToParts(ListNode* head, int k) {
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        std::vector<ListNode*> parts(k);
        ListNode* node = head;
        for (int i = 0; i < k && node != nullptr; ++i) {
            parts[i] = node;
            int size = n / k + (i < n % k ? 1 : 0);
            for (int s = 1; s < size; ++s) node = node->next;
            ListNode* next = node->next;
            node->next = nullptr;
            node = next;
        }
        return parts;
    }
};
