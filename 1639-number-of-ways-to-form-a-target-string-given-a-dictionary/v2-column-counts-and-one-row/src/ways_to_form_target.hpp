#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class WaysToFormTarget {
public:
    int numWays(const std::vector<std::string>& words, const std::string& target) {
        int mod = 1'000'000'007, t = std::ssize(target);
        std::vector<long long> ways(t + 1);
        ways[0] = 1;
        for (int column = 0; column < std::ssize(words[0]); ++column) {
            std::vector<int> count(26);
            for (const std::string& w : words) ++count[w[column] - 'a'];
            for (int j = std::min(t, column + 1); j > 0; --j)
                ways[j] = (ways[j] + ways[j - 1] * count[target[j - 1] - 'a']) % mod;
        }
        return static_cast<int>(ways[t]);
    }
};
