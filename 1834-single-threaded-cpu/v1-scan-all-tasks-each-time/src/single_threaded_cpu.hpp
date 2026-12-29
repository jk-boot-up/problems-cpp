#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class SingleThreadedCpu {
public:
    std::vector<int> getOrder(const std::vector<std::vector<int>>& tasks) {
        int n = std::ssize(tasks);
        std::vector<int> order(n);
        std::vector<bool> done(n);
        long long time = 0;
        for (int k = 0; k < n;) {
            int best = -1, earliest = INT_MAX;
            for (int i = 0; i < n; ++i) {
                if (done[i]) continue;
                earliest = std::min(earliest, tasks[i][0]);
                if (tasks[i][0] <= time && (best < 0 || tasks[i][1] < tasks[best][1])) best = i;
            }
            if (best < 0) {
                time = earliest;
                continue;
            }
            done[best] = true;
            order[k++] = best;
            time += tasks[best][1];
        }
        return order;
    }
};
