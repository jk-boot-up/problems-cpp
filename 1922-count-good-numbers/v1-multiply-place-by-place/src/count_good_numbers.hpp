#pragma once

class CountGoodNumbers {
public:
    int countGoodNumbers(long long n) {
        long long result = 1;
        for (long long i = 0; i < n; ++i) result = result * (i % 2 == 0 ? 5 : 4) % 1'000'000'007;
        return static_cast<int>(result);
    }
};
