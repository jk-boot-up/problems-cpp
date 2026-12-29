#pragma once

#include <iterator>
#include <vector>

class InfectionSequences {
    static constexpr long long MOD = 1'000'000'007;

public:
    int numberOfSequence(int n, const std::vector<int>& sick) {
        std::vector<long long> factorial(n + 1);
        std::vector<long long> inverse(n + 1);
        factorial[0] = 1;
        for (int i = 1; i <= n; ++i) factorial[i] = factorial[i - 1] * i % MOD;
        inverse[n] = power(factorial[n], MOD - 2);
        for (int i = n; i > 0; --i) inverse[i - 1] = inverse[i] * i % MOD;
        long long ways = factorial[n - std::ssize(sick)];
        ways = ways * inverse[sick[0]] % MOD * inverse[n - 1 - sick.back()] % MOD;
        for (int i = 1; i < std::ssize(sick); ++i) {
            int gap = sick[i] - sick[i - 1] - 1;
            if (gap > 0) ways = ways * inverse[gap] % MOD * power(2, gap - 1) % MOD;
        }
        return static_cast<int>(ways);
    }

private:
    long long power(long long base, long long exponent) {
        long long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
};
