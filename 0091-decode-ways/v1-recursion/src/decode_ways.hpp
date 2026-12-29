#pragma once

#include <iterator>
#include <string>

class DecodeWays {
public:
    int numDecodings(const std::string& s) { return count(s, 0); }

private:
    int count(const std::string& s, int i) {
        if (i == std::ssize(s)) return 1;
        if (s[i] == '0') return 0;
        int ways = count(s, i + 1);
        if (i + 1 < std::ssize(s) && std::stoi(s.substr(i, 2)) <= 26) ways += count(s, i + 2);
        return ways;
    }
};
