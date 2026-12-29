#pragma once

#include <bit>
#include <vector>

class MaximumOrSubsets {
public:
    int countMaxOrSubsets(const std::vector<int>& nums) {
        int all = 1 << static_cast<int>(nums.size()), count = 0;
        std::vector<int> or_(all);
        for (int mask = 1; mask < all; ++mask)
            or_[mask] = or_[mask & (mask - 1)] | nums[std::countr_zero(static_cast<unsigned>(mask))];
        for (int x : or_)
            if (x == or_[all - 1]) ++count;
        return count;
    }
};
