#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TaskSchedulerInOrder {
public:
    long long taskSchedulerII(const std::vector<int>& tasks, int space) {
        std::vector<long long> day(tasks.size());
        for (int i = 0; i < std::ssize(tasks); ++i) {
            day[i] = i == 0 ? 1 : day[i - 1] + 1;
            for (int j = i - 1; j >= std::max(0, i - space); --j) {
                if (tasks[j] != tasks[i]) continue;
                day[i] = std::max(day[i], day[j] + space + 1);
                break;
            }
        }
        return day[std::ssize(tasks) - 1];
    }
};
