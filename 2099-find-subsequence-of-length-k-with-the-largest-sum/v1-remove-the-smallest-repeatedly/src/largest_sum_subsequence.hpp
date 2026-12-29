#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestSumSubsequence {
public:
    std::vector<int> maxSubsequence(const std::vector<int>& nums, int k) {
        std::vector<int> list = nums;
        while (std::ssize(list) > k) list.erase(std::min_element(list.begin(), list.end()));
        return list;
    }
};
