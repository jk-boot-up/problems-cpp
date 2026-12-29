#pragma once

#include <vector>

class CountGoodStrings {
public:
    int countGoodStrings(int low, int high, int zero, int one) {
        int mod = 1'000'000'007, total = 0;
        std::vector<int> ways(high + 1);
        ways[0] = 1;
        for (int len = 1; len <= high; ++len) {
            if (len >= zero) ways[len] += ways[len - zero];
            if (len >= one) ways[len] = (ways[len] + ways[len - one]) % mod;
            if (len >= low) total = (total + ways[len]) % mod;
        }
        return total;
    }
};
