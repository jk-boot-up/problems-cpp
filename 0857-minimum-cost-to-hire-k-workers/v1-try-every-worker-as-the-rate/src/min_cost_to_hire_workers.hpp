#pragma once

#include <algorithm>
#include <iterator>
#include <limits>
#include <vector>

class MinCostToHireWorkers {
public:
    double mincostToHireWorkers(const std::vector<int>& quality, const std::vector<int>& wage, int k) {
        double best = std::numeric_limits<double>::max();
        for (int i = 0; i < std::ssize(quality); ++i) {
            std::vector<int> available;
            for (int j = 0; j < std::ssize(quality); ++j)
                if (static_cast<long long>(wage[j]) * quality[i] <= static_cast<long long>(wage[i]) * quality[j])
                    available.push_back(quality[j]);
            if (std::ssize(available) < k) continue;
            std::sort(available.begin(), available.end());
            int sum = 0;
            for (int j = 0; j < k; ++j) sum += available[j];
            best = std::min(best, static_cast<double>(sum) * wage[i] / quality[i]);
        }
        return best;
    }
};
