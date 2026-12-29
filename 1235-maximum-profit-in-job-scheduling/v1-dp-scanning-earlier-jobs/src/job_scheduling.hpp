#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class JobScheduling {
public:
    int jobScheduling(const std::vector<int>& startTime, const std::vector<int>& endTime,
                      const std::vector<int>& profit) {
        int n = std::ssize(profit);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return startTime[a] < startTime[b]; });
        std::vector<int> best(n + 1);
        for (int i = n - 1; i >= 0; --i) {
            int next = i + 1;
            while (next < n && startTime[order[next]] < endTime[order[i]]) ++next;
            best[i] = std::max(best[i + 1], profit[order[i]] + best[next]);
        }
        return best[0];
    }
};
