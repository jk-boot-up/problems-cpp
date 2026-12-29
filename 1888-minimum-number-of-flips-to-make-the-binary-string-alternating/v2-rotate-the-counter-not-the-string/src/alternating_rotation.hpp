#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class AlternatingRotation {
public:
    int minFlips(const std::string& s) {
        int n = std::ssize(s), wrong = 0;
        for (int i = 0; i < n; ++i)
            if (s[i] - '0' != i % 2) ++wrong;
        int best = std::min(wrong, n - wrong);
        for (int i = 0; i < n; ++i) {
            int bit = s[i] - '0';
            if (bit != i % 2) --wrong;
            if (bit != (i + n) % 2) ++wrong;
            best = std::min(best, std::min(wrong, n - wrong));
        }
        return best;
    }
};
