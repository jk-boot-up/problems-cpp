#pragma once

#include <iterator>
#include <string>

class WildcardMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) {
        int i = 0, j = 0, star = -1, mark = 0;
        while (i < std::ssize(s)) {
            if (j < std::ssize(p) && (p[j] == '?' || p[j] == s[i])) {
                ++i;
                ++j;
            } else if (j < std::ssize(p) && p[j] == '*') {
                star = j++;
                mark = i;
            } else if (star >= 0) {
                j = star + 1;
                i = ++mark;
            } else {
                return false;
            }
        }
        while (j < std::ssize(p) && p[j] == '*') ++j;
        return j == std::ssize(p);
    }
};
