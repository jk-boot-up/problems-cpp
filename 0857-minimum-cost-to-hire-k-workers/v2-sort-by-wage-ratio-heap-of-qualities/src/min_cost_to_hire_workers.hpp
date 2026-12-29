#pragma once

#include <algorithm>
#include <iterator>
#include <limits>
#include <queue>
#include <vector>

class MinCostToHireWorkers {
public:
    double mincostToHireWorkers(const std::vector<int>& quality, const std::vector<int>& wage, int k) {
        std::vector<int> order(quality.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) {
            return static_cast<double>(wage[a]) / quality[a] < static_cast<double>(wage[b]) / quality[b];
        });
        std::priority_queue<int> largest;
        double best = std::numeric_limits<double>::max();
        int sum = 0;
        for (int i : order) {
            largest.push(quality[i]);
            sum += quality[i];
            if (std::ssize(largest) > k) {
                sum -= largest.top();
                largest.pop();
            }
            if (std::ssize(largest) == k) best = std::min(best, sum * (static_cast<double>(wage[i]) / quality[i]));
        }
        return best;
    }
};
