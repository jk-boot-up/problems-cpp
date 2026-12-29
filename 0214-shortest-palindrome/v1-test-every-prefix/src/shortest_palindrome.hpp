#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class ShortestPalindrome {
public:
    std::string shortestPalindrome(const std::string& s) {
        int end = std::ssize(s);
        while (end > 0 && !palindrome(s, end)) --end;
        std::string tail = s.substr(end);
        std::reverse(tail.begin(), tail.end());
        return tail + s;
    }

private:
    bool palindrome(const std::string& s, int end) {
        for (int i = 0, j = end - 1; i < j; ++i, --j) {
            if (s[i] != s[j]) return false;
        }
        return true;
    }
};
