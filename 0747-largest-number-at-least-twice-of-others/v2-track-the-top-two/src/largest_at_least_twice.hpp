#pragma once

#include <iterator>
#include <vector>

class LargestAtLeastTwice {
public:
    int dominantIndex(const std::vector<int>& nums) {
        int best = -1, second = -1, idx = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] > best) {
                second = best;
                best = nums[i];
                idx = i;
            } else if (nums[i] > second) {
                second = nums[i];
            }
        }
        return best >= 2 * second ? idx : -1;
    }
};
