#pragma once

#include <random>

#include "list_node.hpp"

class LinkedListRandomNode {
    ListNode* head;
    std::mt19937 rnd;

public:
    explicit LinkedListRandomNode(ListNode* head, std::mt19937 rnd = std::mt19937(std::random_device{}()))
        : head(head), rnd(rnd) {}

    int getRandom() {
        int pick = head->val, i = 1;
        for (ListNode* n = head->next; n != nullptr; n = n->next) {
            ++i;
            if (std::uniform_int_distribution<int>(0, i - 1)(rnd) == 0) pick = n->val;
        }
        return pick;
    }
};
