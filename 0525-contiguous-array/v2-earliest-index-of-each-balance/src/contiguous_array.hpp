#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ContiguousArray {
public:
    int findMaxLength(const std::vector<int>& nums) {
        int n = std::ssize(nums), balance = n, best = 0;
        std::vector<int> first(2 * n + 1, -2);
        first[n] = -1;
        for (int i = 0; i < n; ++i) {
            balance += nums[i] == 1 ? 1 : -1;
            if (first[balance] == -2) first[balance] = i;
            else best = std::max(best, i - first[balance]);
        }
        return best;
    }
};
