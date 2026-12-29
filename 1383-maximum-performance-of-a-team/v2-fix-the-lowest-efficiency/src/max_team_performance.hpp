#pragma once

#include <algorithm>
#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class MaxTeamPerformance {
public:
    int maxPerformance(int n, const std::vector<int>& speed, const std::vector<int>& efficiency, int k) {
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return efficiency[b] < efficiency[a]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> team;
        long long sum = 0, best = 0;
        for (int i : order) {
            team.push(speed[i]);
            sum += speed[i];
            if (std::ssize(team) > k) {
                sum -= team.top();
                team.pop();
            }
            best = std::max(best, sum * efficiency[i]);
        }
        return static_cast<int>(best % 1'000'000'007);
    }
};
