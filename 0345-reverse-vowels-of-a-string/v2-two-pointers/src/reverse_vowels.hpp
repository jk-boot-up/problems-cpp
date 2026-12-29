#pragma once

#include <iterator>
#include <string>

class ReverseVowels {
    static bool vowel(char c) { return static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0; }

public:
    std::string reverseVowels(const std::string& s) {
        std::string a = s;
        for (int l = 0, r = std::ssize(a) - 1; l < r;) {
            if (!vowel(a[l])) ++l;
            else if (!vowel(a[r])) --r;
            else {
                char t = a[l];
                a[l++] = a[r];
                a[r--] = t;
            }
        }
        return a;
    }
};
