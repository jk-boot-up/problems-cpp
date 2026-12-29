#pragma once

#include <iterator>
#include <string>

class RegularExpressionMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) { return match(s, 0, p, 0); }

private:
    bool match(const std::string& s, int i, const std::string& p, int j) {
        if (j == std::ssize(p)) return i == std::ssize(s);
        bool first = i < std::ssize(s) && (p[j] == '.' || p[j] == s[i]);
        if (j + 1 < std::ssize(p) && p[j + 1] == '*') return match(s, i, p, j + 2) || (first && match(s, i + 1, p, j));
        return first && match(s, i + 1, p, j + 1);
    }
};
