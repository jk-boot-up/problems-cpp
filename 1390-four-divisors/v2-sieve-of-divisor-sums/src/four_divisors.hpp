#pragma once

#include <algorithm>
#include <vector>

class FourDivisors {
public:
    int sumFourDivisors(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        std::vector<int> sum(max + 1);
        for (int d = 1; d <= max; ++d) {
            for (int m = d; m <= max; m += d) {
                ++count[m];
                sum[m] += d;
            }
        }
        int total = 0;
        for (int x : nums)
            if (count[x] == 4) total += sum[x];
        return total;
    }
};
