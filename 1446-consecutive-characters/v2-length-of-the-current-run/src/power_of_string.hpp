#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class PowerOfString {
public:
    int maxPower(const std::string& s) {
        int best = 1, run = 1;
        for (int i = 1; i < std::ssize(s); ++i) {
            run = s[i] == s[i - 1] ? run + 1 : 1;
            best = std::max(best, run);
        }
        return best;
    }
};
