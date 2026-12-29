#pragma once

#include <climits>
#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class TotalCostToHire {
public:
    long long totalCost(const std::vector<int>& costs, int k, int candidates) {
        std::priority_queue<int, std::vector<int>, std::greater<>> left;
        std::priority_queue<int, std::vector<int>, std::greater<>> right;
        int lo = 0, hi = std::ssize(costs) - 1;
        long long total = 0;
        for (int session = 0; session < k; ++session) {
            while (std::ssize(left) < candidates && lo <= hi) left.push(costs[lo++]);
            while (std::ssize(right) < candidates && lo <= hi) right.push(costs[hi--]);
            int a = left.empty() ? INT_MAX : left.top();
            int b = right.empty() ? INT_MAX : right.top();
            if (a <= b) {
                total += left.top();
                left.pop();
            } else {
                total += right.top();
                right.pop();
            }
        }
        return total;
    }
};
