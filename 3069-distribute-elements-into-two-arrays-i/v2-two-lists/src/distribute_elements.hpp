#pragma once

#include <iterator>
#include <vector>

class DistributeElements {
public:
    std::vector<int> resultArray(const std::vector<int>& nums) {
        std::vector<int> a = {nums[0]};
        std::vector<int> b = {nums[1]};
        for (int i = 2; i < std::ssize(nums); ++i) (a.back() > b.back() ? a : b).push_back(nums[i]);
        a.insert(a.end(), b.begin(), b.end());
        return a;
    }
};
