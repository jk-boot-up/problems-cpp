#pragma once

#include <iterator>
#include <vector>

class FlipThreeToOnes {
public:
    int minOperations(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int operations = 0, n = std::ssize(a);
        for (int i = 0; i + 2 < n; ++i) {
            if (a[i] == 1) continue;
            for (int j = i; j < i + 3; ++j) a[j] ^= 1;
            ++operations;
        }
        return a[n - 2] == 1 && a[n - 1] == 1 ? operations : -1;
    }
};
