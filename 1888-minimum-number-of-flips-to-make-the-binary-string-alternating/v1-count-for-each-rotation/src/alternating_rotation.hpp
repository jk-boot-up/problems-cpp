#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class AlternatingRotation {
public:
    int minFlips(const std::string& s) {
        int n = std::ssize(s), best = n;
        for (int r = 0; r < n; ++r) {
            int wrong = 0;
            for (int i = 0; i < n; ++i)
                if (s[(r + i) % n] - '0' != i % 2) ++wrong;
            best = std::min(best, std::min(wrong, n - wrong));
        }
        return best;
    }
};
