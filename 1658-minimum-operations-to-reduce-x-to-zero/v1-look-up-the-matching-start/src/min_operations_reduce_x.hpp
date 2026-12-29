#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class MinOperationsReduceX {
public:
    int minOperations(const std::vector<int>& nums, int x) {
        int n = std::ssize(nums), sum = 0, best = n + 1;
        MyHashMap<int, int> left;
        left[0] = 0;
        for (int i = 0; i < n; ++i) left[sum += nums[i]] = i + 1;
        sum = 0;
        for (int taken = 0; taken <= n; ++taken) {
            std::optional<int> front = left.get(x - sum);
            if (front.has_value() && (*front) + taken <= n) best = std::min(best, (*front) + taken);
            if (taken < n) sum += nums[n - 1 - taken];
        }
        return best > n ? -1 : best;
    }
};
