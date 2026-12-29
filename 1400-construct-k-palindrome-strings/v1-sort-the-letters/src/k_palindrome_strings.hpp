#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class KPalindromeStrings {
public:
    bool canConstruct(const std::string& s, int k) {
        std::string letters = s;
        std::sort(letters.begin(), letters.end());
        int odd = 0;
        for (int i = 0, j = 0; i < std::ssize(letters); i = j) {
            while (j < std::ssize(letters) && letters[j] == letters[i]) ++j;
            odd += (j - i) % 2;
        }
        return odd <= k && k <= std::ssize(letters);
    }
};
