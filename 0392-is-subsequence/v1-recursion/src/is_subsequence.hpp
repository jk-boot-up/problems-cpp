#pragma once

#include <iterator>
#include <string>

class IsSubsequence {
public:
    bool isSubsequence(const std::string& s, const std::string& t) { return contained(s, 0, t, 0); }

private:
    bool contained(const std::string& s, int i, const std::string& t, int j) {
        if (i == std::ssize(s)) return true;
        if (j == std::ssize(t)) return false;
        return contained(s, s[i] == t[j] ? i + 1 : i, t, j + 1);
    }
};
