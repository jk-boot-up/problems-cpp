#pragma once

#include <cstddef>
#include <random>
#include <vector>

#include "list_node.hpp"

class LinkedListRandomNode {
    std::vector<int> values;
    std::mt19937 rnd;

public:
    explicit LinkedListRandomNode(ListNode* head, std::mt19937 rnd = std::mt19937(std::random_device{}())) : rnd(rnd) {
        for (ListNode* n = head; n != nullptr; n = n->next) values.push_back(n->val);
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(rnd)]; }
};
