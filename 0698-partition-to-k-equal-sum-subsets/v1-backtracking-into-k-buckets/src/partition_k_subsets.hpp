#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PartitionKSubsets {
public:
    bool canPartitionKSubsets(const std::vector<int>& nums, int k) {
        int sum = 0;
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        std::vector<int> bucket(k);
        return place(sorted, static_cast<int>(sorted.size()) - 1, bucket, sum / k);
    }

private:
    bool place(const std::vector<int>& nums, int i, std::vector<int>& bucket, int target) {
        if (i < 0) return true;
        for (int b = 0; b < std::ssize(bucket); ++b) {
            if (bucket[b] + nums[i] > target || (b > 0 && bucket[b] == bucket[b - 1])) continue;
            bucket[b] += nums[i];
            if (place(nums, i - 1, bucket, target)) return true;
            bucket[b] -= nums[i];
        }
        return false;
    }
};
