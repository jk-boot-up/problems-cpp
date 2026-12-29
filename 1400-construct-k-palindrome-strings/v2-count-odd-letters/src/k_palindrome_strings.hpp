#pragma once

#include <bit>
#include <iterator>
#include <string>

class KPalindromeStrings {
public:
    bool canConstruct(const std::string& s, int k) {
        int odd = 0;
        for (char c : s) odd ^= 1 << (c - 'a');
        return std::popcount(static_cast<unsigned>(odd)) <= k && k <= std::ssize(s);
    }
};
