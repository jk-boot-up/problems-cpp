#pragma once

#include <vector>

class PaintGrid {
    static constexpr int MOD = 1'000'000'007;

public:
    int numOfWays(int n) {
        std::vector<std::vector<long long>> power = {{3, 2}, {2, 2}};
        std::vector<std::vector<long long>> result = {{1, 0}, {0, 1}};
        for (int e = n - 1; e > 0; e >>= 1) {
            if ((e & 1) == 1) result = multiply(result, power);
            power = multiply(power, power);
        }
        return static_cast<int>(6 * (result[0][0] + result[0][1] + result[1][0] + result[1][1]) % MOD);
    }

private:
    std::vector<std::vector<long long>> multiply(const std::vector<std::vector<long long>>& a,
                                                 const std::vector<std::vector<long long>>& b) {
        std::vector<std::vector<long long>> c(2, std::vector<long long>(2));
        for (int i = 0; i < 2; ++i)
            for (int j = 0; j < 2; ++j) c[i][j] = (a[i][0] * b[0][j] + a[i][1] * b[1][j]) % MOD;
        return c;
    }
};
