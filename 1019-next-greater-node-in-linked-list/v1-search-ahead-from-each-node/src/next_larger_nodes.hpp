#pragma once

#include <vector>

#include "list_node.hpp"

class NextLargerNodes {
public:
    std::vector<int> nextLargerNodes(ListNode* head) {
        int n = 0;
        for (ListNode* a = head; a != nullptr; a = a->next) ++n;
        std::vector<int> answer(n);
        int i = 0;
        for (ListNode* a = head; a != nullptr; a = a->next, ++i) {
            ListNode* b = a->next;
            while (b != nullptr && b->val <= a->val) b = b->next;
            if (b != nullptr) answer[i] = b->val;
        }
        return answer;
    }
};
