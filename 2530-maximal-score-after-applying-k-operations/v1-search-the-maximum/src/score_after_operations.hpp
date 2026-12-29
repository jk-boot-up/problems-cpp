#pragma once

#include <iterator>
#include <vector>

class ScoreAfterOperations {
public:
    long long maxKelements(std::vector<int> nums, int k) {
        long long score = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < std::ssize(nums); ++i)
                if (nums[i] > nums[best]) best = i;
            score += nums[best];
            nums[best] = (nums[best] + 2) / 3;
        }
        return score;
    }
};
