#pragma once

#include <iterator>
#include <vector>

class NicePairs {
public:
    int countNicePairs(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> reversed(n);
        for (int i = 0; i < n; ++i)
            for (int rest = nums[i]; rest > 0; rest /= 10) reversed[i] = 10 * reversed[i] + rest % 10;
        long long pairs = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if (nums[i] + reversed[j] == nums[j] + reversed[i]) ++pairs;
        return static_cast<int>(pairs % 1'000'000'007);
    }
};
