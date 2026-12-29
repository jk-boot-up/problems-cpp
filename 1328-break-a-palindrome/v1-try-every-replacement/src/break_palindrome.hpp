#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class BreakPalindrome {
public:
    std::string breakPalindrome(const std::string& palindrome) {
        std::string best = "";
        for (int i = 0; i < std::ssize(palindrome); ++i) {
            for (char c = 'a'; c <= 'b'; ++c) {
                std::string b = palindrome;
                b[i] = c;
                std::string s = b;
                std::reverse(b.begin(), b.end());
                if (s == b) continue;
                if (best.empty() || s.compare(best) < 0) best = s;
            }
        }
        return best;
    }
};
