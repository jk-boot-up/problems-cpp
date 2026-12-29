#pragma once

#include <vector>

class SubarraysDivisibleByK {
public:
    int subarraysDivByK(const std::vector<int>& nums, int k) {
        std::vector<int> seen(k);
        seen[0] = 1;
        int remainder = 0, total = 0;
        for (int x : nums) {
            remainder = ((remainder + x) % k + k) % k;
            total += seen[remainder]++;
        }
        return total;
    }
};
