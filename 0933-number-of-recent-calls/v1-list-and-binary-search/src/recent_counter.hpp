#pragma once

#include <algorithm>
#include <vector>

class RecentCounter {
    std::vector<int> times;

public:
    int ping(int t) {
        times.push_back(t);
        return static_cast<int>(times.end() - std::lower_bound(times.begin(), times.end(), t - 3000));
    }
};
