#pragma once

#include <vector>

class CountingBits {
public:
    std::vector<int> countBits(int n) {
        std::vector<int> count(n + 1);
        for (int i = 0; i <= n; ++i)
            for (int x = i; x != 0; x &= x - 1) ++count[i];
        return count;
    }
};
