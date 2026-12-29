#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class OddEvenLinkedList {
public:
    ListNode* oddEvenList(ListNode* head) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        for (int start = 0; start < 2; ++start) {
            for (int i = start; i < std::ssize(nodes); i += 2) {
                tail->next = nodes[i];
                tail = tail->next;
            }
        }
        tail->next = nullptr;
        return dummy->next;
    }
};
