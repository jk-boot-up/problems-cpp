#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class DistinctWindowSum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> last;
        long long sum = 0, best = 0;
        int from = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            sum += nums[i];
            int start = std::max(from, std::max(i - k + 1, last.getOrDefault(nums[i], -1) + 1));
            while (from < start) sum -= nums[from++];
            last[nums[i]] = i;
            if (i - from + 1 == k) best = std::max(best, sum);
        }
        return best;
    }
};
