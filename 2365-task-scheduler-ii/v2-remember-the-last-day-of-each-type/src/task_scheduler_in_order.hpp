#pragma once

#include <algorithm>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class TaskSchedulerInOrder {
public:
    long long taskSchedulerII(const std::vector<int>& tasks, int space) {
        MyHashMap<int, long long> last;
        long long day = 0;
        for (int t : tasks) {
            ++day;
            std::optional<long long> before = last.get(t);
            if (before.has_value()) day = std::max(day, (*before) + space + 1);
            last[t] = day;
        }
        return day;
    }
};
