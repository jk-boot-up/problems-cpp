#pragma once

#include <iterator>
#include <vector>

class EvenPartitions {
public:
    int countPartitions(const std::vector<int>& nums) {
        int count = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            int difference = 0;
            for (int j = 0; j < std::ssize(nums); ++j) difference += j <= i ? nums[j] : -nums[j];
            if (difference % 2 == 0) ++count;
        }
        return count;
    }
};
