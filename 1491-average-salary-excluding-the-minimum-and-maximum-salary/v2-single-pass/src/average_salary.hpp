#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class AverageSalary {
public:
    double average(const std::vector<int>& salary) {
        long long sum = 0;
        int min = INT_MAX, max = INT_MIN;
        for (int s : salary) {
            sum += s;
            min = std::min(min, s);
            max = std::max(max, s);
        }
        return static_cast<double>(sum - min - max) / (static_cast<int>(salary.size()) - 2);
    }
};
