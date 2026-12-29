#pragma once

#include <algorithm>
#include <vector>

class TwoKeysKeyboard {
public:
    int minSteps(int n) {
        std::vector<int> best(n + 1);
        for (int i = 2; i <= n; ++i) {
            best[i] = i;
            for (int d = 2; d < i; ++d)
                if (i % d == 0) best[i] = std::min(best[i], best[d] + i / d);
        }
        return best[n];
    }
};
