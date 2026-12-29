#pragma once

#include <algorithm>
#include <iterator>
#include <limits>
#include <vector>

#include "string_utils.hpp"

class SumOfAverages {
public:
    double largestSumOfAverages(const std::vector<int>& nums, int k) { return split(nums, 0, k); }

private:
    double split(const std::vector<int>& nums, int from, int k) {
        if (from == std::ssize(nums)) return 0;
        if (k == 0) return -std::numeric_limits<double>::infinity();
        double best = 0, sum = 0;
        for (int to = from; to < std::ssize(nums); ++to) {
            sum += nums[to];
            best = std::max(best, sum / (to - from + 1) + split(nums, to + 1, k - 1));
        }
        return best;
    }
};
