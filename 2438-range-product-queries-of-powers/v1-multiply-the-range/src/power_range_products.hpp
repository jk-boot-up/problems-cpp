#pragma once

#include <iterator>
#include <vector>

class PowerRangeProducts {
public:
    std::vector<int> productQueries(int n, const std::vector<std::vector<int>>& queries) {
        std::vector<int> powers;
        for (int rest = n; rest > 0; rest &= rest - 1) powers.push_back(rest & -rest);
        std::vector<int> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            long long product = 1;
            for (int j = queries[i][0]; j <= queries[i][1]; ++j) product = product * powers[j] % 1'000'000'007;
            out[i] = static_cast<int>(product);
        }
        return out;
    }
};
