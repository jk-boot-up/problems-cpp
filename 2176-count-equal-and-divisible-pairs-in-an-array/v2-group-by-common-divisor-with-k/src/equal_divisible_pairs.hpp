#pragma once

#include <iterator>
#include <numeric>
#include <vector>

#include "my_hash_map.hpp"

class EqualDivisiblePairs {
public:
    int countPairs(const std::vector<int>& nums, int k) {
        MyHashMap<int, std::vector<int>> byValue;  // value -> count by gcd(i, k)
        int pairs = 0;
        for (int j = 0; j < std::ssize(nums); ++j) {
            std::vector<int>& count = byValue[nums[j]];
            if (count.empty()) count.resize(k + 1);
            int g = std::gcd(j, k);
            for (int d = 1; d <= k; ++d) {
                if (d * g % k == 0) pairs += count[d];
            }
            ++count[g];
        }
        return pairs;
    }
};
