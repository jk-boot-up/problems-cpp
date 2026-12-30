#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class ZeroArrayTwo {
public:
    int minZeroArray(const std::vector<int>& nums, const std::vector<std::vector<int>>& queries) {
        int lo = 0, hi = std::ssize(queries);
        if (!enough(nums, queries, hi)) return -1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (enough(nums, queries, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    bool enough(const std::vector<int>& nums, const std::vector<std::vector<int>>& queries, int k) {
        std::vector<long long> change(nums.size() + 1);
        for (int i = 0; i < k; ++i) {
            change[queries[i][0]] += queries[i][2];
            change[queries[i][1] + 1] -= queries[i][2];
        }
        long long active = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            if ((active += change[i]) < nums[i]) return false;
        return true;
    }
};
