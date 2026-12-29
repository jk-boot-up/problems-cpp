#pragma once

#include <iterator>
#include <vector>

class InfectionSequences {
public:
    int numberOfSequence(int n, const std::vector<int>& sick) {
        int mod = 1'000'000'007, row = 0;
        std::vector<long long> choose(n + 1);
        choose[0] = 1;
        long long ways = 1;
        for (int i = 0; i <= std::ssize(sick); ++i) {
            int from = i == 0 ? 0 : sick[i - 1] + 1, to = i == std::ssize(sick) ? n : sick[i], gap = to - from;
            for (int target = row + gap; row < target; ++row)
                for (int j = row + 1; j > 0; --j) choose[j] = (choose[j] + choose[j - 1]) % mod;
            ways = ways * choose[gap] % mod;
            if (i > 0 && i < std::ssize(sick))
                for (int k = 1; k < gap; ++k) ways = ways * 2 % mod;
        }
        return static_cast<int>(ways);
    }
};
