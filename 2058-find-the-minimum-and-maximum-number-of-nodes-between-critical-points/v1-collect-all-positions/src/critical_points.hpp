#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

#include "list_node.hpp"

class CriticalPoints {
public:
    std::vector<int> nodesBetweenCriticalPoints(ListNode* head) {
        std::vector<int> points;
        int at = 1;
        for (ListNode* a = head; a->next->next != nullptr; a = a->next, ++at) {
            int x = a->val, y = a->next->val, z = a->next->next->val;
            if ((y > x && y > z) || (y < x && y < z)) points.push_back(at);
        }
        if (std::ssize(points) < 2) return {-1, -1};
        int smallest = INT_MAX;
        for (int i = 1; i < std::ssize(points); ++i) smallest = std::min(smallest, points[i] - points[i - 1]);
        return {smallest, points.back() - points.front()};
    }
};
