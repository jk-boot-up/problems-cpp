#pragma once

#include <bit>
#include <iterator>
#include <vector>

class PowerRangeProducts {
public:
    std::vector<int> productQueries(int n, const std::vector<std::vector<int>>& queries) {
        std::vector<int> prefix(std::popcount(static_cast<unsigned>(n)) + 1);
        std::vector<int> power(436);
        int count = 0;
        for (int bit = 0; bit < 30; ++bit) {
            if (((n >> bit) & 1) == 0) continue;
            prefix[count + 1] = prefix[count] + bit;
            ++count;
        }
        power[0] = 1;
        for (int i = 1; i < std::ssize(power); ++i) power[i] = 2 * power[i - 1] % 1'000'000'007;
        std::vector<int> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = power[prefix[queries[i][1] + 1] - prefix[queries[i][0]]];
        return out;
    }
};
