#pragma once

#include <iterator>
#include <string>
#include <vector>

class SummaryRanges {
public:
    std::vector<std::string> summaryRanges(const std::vector<int>& nums) {
        std::vector<std::string> out;
        int start = 0;
        while (start < std::ssize(nums)) {
            int step = 1;
            while (inRun(nums, start, start + step)) step *= 2;
            int end = start + step / 2;
            for (; step > 0; step /= 2)
                if (inRun(nums, start, end + step)) end += step;
            out.push_back(start == end ? std::to_string(nums[start])
                                       : std::to_string(nums[start]) + "->" + std::to_string(nums[end]));
            start = end + 1;
        }
        return out;
    }

private:
    bool inRun(const std::vector<int>& nums, int start, int i) {
        return i < std::ssize(nums) && static_cast<long long>(nums[i]) - nums[start] == i - start;
    }
};
