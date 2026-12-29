#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MaxVowels {
    static int v(char c) { return static_cast<int>(std::string("aeiou").find(c)) >= 0 ? 1 : 0; }

public:
    int maxVowels(const std::string& s, int k) {
        int count = 0, best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            count += v(s[i]);
            if (i >= k) count -= v(s[i - k]);
            best = std::max(best, count);
        }
        return best;
    }
};
