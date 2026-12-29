#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxRunningTime {
public:
    long long maxRunTime(int n, std::vector<int> batteries) {
        std::sort(batteries.begin(), batteries.end());
        long long sum = 0;
        for (int b : batteries) sum += b;
        for (int i = std::ssize(batteries) - 1; batteries[i] > sum / n; --i) {
            sum -= batteries[i];
            --n;
        }
        return sum / n;
    }
};
