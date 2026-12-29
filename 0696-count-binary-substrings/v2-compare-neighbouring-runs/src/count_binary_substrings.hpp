#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class CountBinarySubstrings {
public:
    int countBinarySubstrings(const std::string& s) {
        int previous = 0, current = 1, total = 0;
        for (int i = 1; i < std::ssize(s); ++i) {
            if (s[i] == s[i - 1]) ++current;
            else {
                total += std::min(previous, current);
                previous = current;
                current = 1;
            }
        }
        return total + std::min(previous, current);
    }
};
