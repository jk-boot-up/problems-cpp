#pragma once

#include <iterator>
#include <string>
#include <vector>

class SummaryRanges {
public:
    std::vector<std::string> summaryRanges(const std::vector<int>& nums) {
        std::vector<std::string> out;
        for (int i = 0; i < std::ssize(nums);) {
            int j = i;
            while (j + 1 < std::ssize(nums) && nums[j + 1] == nums[j] + 1) ++j;
            out.push_back(i == j ? std::to_string(nums[i]) : std::to_string(nums[i]) + "->" + std::to_string(nums[j]));
            i = j + 1;
        }
        return out;
    }
};
