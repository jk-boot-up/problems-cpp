#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class PowerOfString {
public:
    int maxPower(const std::string& s) {
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            int j = i;
            while (j < std::ssize(s) && s[j] == s[i]) ++j;
            best = std::max(best, j - i);
        }
        return best;
    }
};
