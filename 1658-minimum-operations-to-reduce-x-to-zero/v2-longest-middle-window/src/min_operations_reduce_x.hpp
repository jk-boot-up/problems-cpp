#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinOperationsReduceX {
public:
    int minOperations(const std::vector<int>& nums, int x) {
        long long total = 0;
        for (int v : nums) total += v;
        long long need = total - x;
        if (need < 0) return -1;
        int best = -1, lo = 0;
        long long sum = 0;
        for (int hi = 0; hi < std::ssize(nums); ++hi) {
            sum += nums[hi];
            while (sum > need) sum -= nums[lo++];
            if (sum == need) best = std::max(best, hi - lo + 1);
        }
        if (need == 0) best = std::max(best, 0);
        return best < 0 ? -1 : static_cast<int>(nums.size()) - best;
    }
};
