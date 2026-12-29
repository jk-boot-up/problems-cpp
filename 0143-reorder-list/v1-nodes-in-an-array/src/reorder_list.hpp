#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class ReorderList {
public:
    void reorderList(ListNode* head) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        int i = 0, j = std::ssize(nodes) - 1;
        while (i < j) {
            nodes[i++]->next = nodes[j];
            if (i < j) nodes[j--]->next = nodes[i];
        }
        nodes[i]->next = nullptr;
    }
};
