#pragma once

#include <algorithm>
#include <vector>

class CountPrimes {
public:
    int countPrimes(int n) {
        std::vector<bool> composite(std::max(n, 2));
        int count = 0;
        for (int i = 2; i < n; ++i) {
            if (composite[i]) continue;
            ++count;
            for (long long j = static_cast<long long>(i) * i; j < n; j += i) composite[static_cast<int>(j)] = true;
        }
        return count;
    }
};
