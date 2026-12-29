#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class OrderedTripletValue {
public:
    long long maximumTripletValue(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> after(n + 1);
        for (int i = n - 1; i >= 0; --i) after[i] = std::max(after[i + 1], nums[i]);
        long long best = 0;
        int before = nums[0];
        for (int j = 1; j < n - 1; ++j) {
            best = std::max(best, static_cast<long long>(before - nums[j]) * after[j + 1]);
            before = std::max(before, nums[j]);
        }
        return best;
    }
};
