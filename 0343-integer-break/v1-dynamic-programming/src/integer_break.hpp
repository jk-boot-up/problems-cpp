#pragma once

#include <algorithm>
#include <vector>

class IntegerBreak {
public:
    int integerBreak(int n) {
        std::vector<int> best(n + 1);
        best[1] = 1;
        for (int i = 2; i <= n; ++i)
            for (int j = 1; j < i; ++j) best[i] = std::max(best[i], j * std::max(i - j, best[i - j]));
        return best[n];
    }
};
