#pragma once

#include <iterator>
#include <vector>

class RunningSum {
public:
    std::vector<int> runningSum(const std::vector<int>& nums) {
        std::vector<int> out = nums;
        for (int i = 1; i < std::ssize(out); ++i) out[i] += out[i - 1];
        return out;
    }
};
