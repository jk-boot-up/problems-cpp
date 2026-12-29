#pragma once

#include <iterator>
#include <vector>

class SetMismatch {
public:
    std::vector<int> findErrorNums(const std::vector<int>& nums) {
        long long difference = 0, squares = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long expected = i + 1, x = nums[i];
            difference += x - expected;
            squares += x * x - expected * expected;
        }
        long long sum = squares / difference;
        int duplicate = static_cast<int>((sum + difference) / 2);
        return {duplicate, static_cast<int>(sum - duplicate)};
    }
};
