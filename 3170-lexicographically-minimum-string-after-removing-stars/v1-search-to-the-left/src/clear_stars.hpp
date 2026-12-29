#pragma once

#include <iterator>
#include <string>

#include "string_utils.hpp"

class ClearStars {
public:
    std::string clearStars(const std::string& s) {
        std::string a = s;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] != '*') continue;
            int best = -1;
            for (int j = i - 1; j >= 0; --j)
                if (a[j] != '*' && (best < 0 || a[j] < a[best])) best = j;
            a[best] = '*';
        }
        return replaceAll(a, "*", "");
    }
};
