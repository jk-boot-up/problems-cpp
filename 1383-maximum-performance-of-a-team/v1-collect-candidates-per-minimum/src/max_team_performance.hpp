#pragma once

#include <algorithm>
#include <functional>
#include <vector>

class MaxTeamPerformance {
public:
    int maxPerformance(int n, const std::vector<int>& speed, const std::vector<int>& efficiency, int k) {
        long long best = 0;
        for (int i = 0; i < n; ++i) {
            std::vector<int> speeds;
            for (int j = 0; j < n; ++j)
                if (efficiency[j] >= efficiency[i]) speeds.push_back(speed[j]);
            std::sort(speeds.begin(), speeds.end(), std::greater<>());
            long long sum = 0;
            for (int j = 0; j < std::min(k, static_cast<int>(speeds.size())); ++j) sum += speeds[j];
            best = std::max(best, sum * efficiency[i]);
        }
        return static_cast<int>(best % 1'000'000'007);
    }
};
