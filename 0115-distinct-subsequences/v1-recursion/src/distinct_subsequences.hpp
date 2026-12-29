#pragma once

#include <iterator>
#include <string>

class DistinctSubsequences {
public:
    int numDistinct(const std::string& s, const std::string& t) { return count(s, 0, t, 0); }

private:
    int count(const std::string& s, int i, const std::string& t, int j) {
        if (j == std::ssize(t)) return 1;
        if (std::ssize(s) - i < std::ssize(t) - j) return 0;
        int ways = count(s, i + 1, t, j);
        if (s[i] == t[j]) ways += count(s, i + 1, t, j + 1);
        return ways;
    }
};
