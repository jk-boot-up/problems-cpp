#pragma once

#include <iterator>
#include <vector>

class ConcatenationOfArray {
public:
    std::vector<int> getConcatenation(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> ans(2 * n);
        for (int i = 0; i < n; ++i) ans[i] = ans[i + n] = nums[i];
        return ans;
    }
};
