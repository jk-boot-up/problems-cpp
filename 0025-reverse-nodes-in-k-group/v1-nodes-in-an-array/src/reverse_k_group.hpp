#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "list_node.hpp"

class ReverseKGroup {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        for (int start = 0; start + k <= std::ssize(nodes); start += k)
            std::reverse(nodes.begin() + start, nodes.begin() + start + k);
        for (int i = 0; i < std::ssize(nodes); ++i) nodes[i]->next = i + 1 < std::ssize(nodes) ? nodes[i + 1] : nullptr;
        return nodes.empty() ? nullptr : nodes.front();
    }
};
