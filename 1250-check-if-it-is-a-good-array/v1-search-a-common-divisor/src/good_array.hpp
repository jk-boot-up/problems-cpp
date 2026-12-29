#pragma once

#include <vector>

class GoodArray {
public:
    bool isGoodArray(const std::vector<int>& nums) {
        int first = nums[0];
        if (first == 1) return true;
        if (dividesAll(nums, first)) return false;
        for (int d = 2; static_cast<long long>(d) * d <= first; ++d)
            if (first % d == 0 && (dividesAll(nums, d) || dividesAll(nums, first / d))) return false;
        return true;
    }

private:
    bool dividesAll(const std::vector<int>& nums, int d) {
        for (int x : nums)
            if (x % d != 0) return false;
        return true;
    }
};
