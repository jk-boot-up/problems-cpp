#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MostFrequentAfterIncrements {
public:
    int maxFrequency(std::vector<int> nums, int k) {
        std::sort(nums.begin(), nums.end());
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long left = k;
            int j = i;
            while (j >= 0 && nums[i] - nums[j] <= left) left -= nums[i] - nums[j--];
            best = std::max(best, i - j);
        }
        return best;
    }
};
