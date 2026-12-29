#pragma once

#include <vector>

class CountingBits {
public:
    std::vector<int> countBits(int n) {
        std::vector<int> ans(n + 1);
        for (int i = 1; i <= n; ++i) ans[i] = ans[i >> 1] + (i & 1);
        return ans;
    }
};
