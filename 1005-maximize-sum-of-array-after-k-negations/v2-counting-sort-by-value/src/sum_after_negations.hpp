#pragma once

#include <algorithm>
#include <cstdlib>
#include <vector>

class SumAfterNegations {
public:
    int largestSumAfterKNegations(const std::vector<int>& nums, int k) {
        std::vector<int> count(201);
        int sum = 0, smallest = 100;
        for (int x : nums) {
            ++count[x + 100];
            sum += x;
            smallest = std::min(smallest, std::abs(x));
        }
        for (int x = -100; x < 0 && k > 0; ++x) {
            int flips = std::min(k, count[x + 100]);
            sum -= 2 * x * flips;
            k -= flips;
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
};
