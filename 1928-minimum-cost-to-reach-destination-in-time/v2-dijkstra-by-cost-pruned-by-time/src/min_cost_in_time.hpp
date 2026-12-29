#pragma once

#include <climits>
#include <iterator>
#include <queue>
#include <vector>

class MinCostInTime {
public:
    int minCost(int maxTime, const std::vector<std::vector<int>>& edges, const std::vector<int>& passingFees) {
        int n = std::ssize(passingFees);
        std::vector<std::vector<std::vector<int>>> roads(n);
        for (const std::vector<int>& e : edges) {
            roads[e[0]].push_back({e[1], e[2]});
            roads[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> fastest(n, INT_MAX);
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({passingFees[0], 0, 0});
        while (!queue.empty()) {
            std::vector<int> s = queue.top();
            queue.pop();
            int cost = s[0], time = s[1], city = s[2];
            if (city == n - 1) return cost;
            if (time >= fastest[city]) continue;
            fastest[city] = time;
            for (const std::vector<int>& r : roads[city]) {
                int arrival = time + r[1];
                if (arrival <= maxTime && arrival < fastest[r[0]])
                    queue.push({cost + passingFees[r[0]], arrival, r[0]});
            }
        }
        return -1;
    }
};
