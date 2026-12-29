#pragma once

#include <algorithm>
#include <string>
#include <vector>

class TaskScheduler {
public:
    int leastInterval(const std::string& tasks, int n) {
        std::vector<int> count(26);
        for (char t : tasks) ++count[t - 'A'];
        int maxCount = 0, tied = 0;
        for (int c : count) {
            if (c > maxCount) {
                maxCount = c;
                tied = 1;
            } else if (c == maxCount) ++tied;
        }
        return std::max(static_cast<int>(tasks.size()), (maxCount - 1) * (n + 1) + tied);
    }
};
