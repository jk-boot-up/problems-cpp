#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class SuperUglyNumber {
public:
    int nthSuperUglyNumber(int n, const std::vector<int>& primes) {
        std::vector<long long> ugly(n);
        ugly[0] = 1;
        std::vector<int> idx(primes.size());
        for (int i = 1; i < n; ++i) {
            long long next = LLONG_MAX;
            for (int j = 0; j < std::ssize(primes); ++j) next = std::min(next, ugly[idx[j]] * primes[j]);
            ugly[i] = next;
            for (int j = 0; j < std::ssize(primes); ++j)
                if (ugly[idx[j]] * primes[j] == next) ++idx[j];
        }
        return static_cast<int>(ugly[n - 1]);
    }
};
