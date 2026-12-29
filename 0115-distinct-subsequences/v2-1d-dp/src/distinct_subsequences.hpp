#pragma once

#include <iterator>
#include <string>
#include <vector>

class DistinctSubsequences {
public:
    int numDistinct(const std::string& s, const std::string& t) {
        int n = std::ssize(t);
        std::vector<long long> ways(n + 1);
        ways[0] = 1;
        for (char c : s) {
            for (int j = n; j >= 1; --j) {
                if (t[j - 1] == c) ways[j] += ways[j - 1];
            }
        }
        return static_cast<int>(ways[n]);
    }
};
