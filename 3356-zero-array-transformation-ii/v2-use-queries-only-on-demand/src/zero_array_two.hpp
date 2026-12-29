#pragma once

#include <iterator>
#include <vector>

class ZeroArrayTwo {
public:
    int minZeroArray(const std::vector<int>& nums, const std::vector<std::vector<int>>& queries) {
        int n = std::ssize(nums), used = 0;
        long long active = 0;
        std::vector<long long> change(n + 1);
        for (int i = 0; i < n; ++i) {
            active += change[i];
            while (active < nums[i]) {
                if (used == std::ssize(queries)) return -1;
                const std::vector<int>& q = queries[used++];
                if (q[1] < i) continue;
                if (q[0] <= i) active += q[2];
                else change[q[0]] += q[2];
                change[q[1] + 1] -= q[2];
            }
        }
        return used;
    }
};
