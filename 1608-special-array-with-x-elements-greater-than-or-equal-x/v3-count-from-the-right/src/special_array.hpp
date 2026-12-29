#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SpecialArray {
public:
    int specialArray(const std::vector<int>& nums) {
        int n = std::ssize(nums), atLeast = 0;
        std::vector<int> count(n + 1);
        for (int v : nums) ++count[std::min(v, n)];
        for (int x = n; x > 0; --x) {
            atLeast += count[x];
            if (atLeast == x) return x;
        }
        return -1;
    }
};
