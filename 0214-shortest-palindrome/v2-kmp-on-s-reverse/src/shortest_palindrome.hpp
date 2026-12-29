#pragma once

#include <iterator>
#include <string>
#include <vector>

class ShortestPalindrome {
public:
    std::string shortestPalindrome(const std::string& s) {
        std::string reversed = std::string(s.rbegin(), s.rend());
        std::string t = s + "#" + reversed;
        std::vector<int> fail(t.size());
        for (int i = 1, k = 0; i < std::ssize(t); ++i) {
            while (k > 0 && t[i] != t[k]) k = fail[k - 1];
            if (t[i] == t[k]) ++k;
            fail[i] = k;
        }
        return reversed.substr(0, std::ssize(s) - fail[std::ssize(t) - 1]) + s;
    }
};
