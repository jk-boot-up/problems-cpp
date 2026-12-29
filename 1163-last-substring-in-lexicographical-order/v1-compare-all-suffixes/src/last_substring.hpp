#pragma once

#include <iterator>
#include <string>

class LastSubstring {
public:
    std::string lastSubstring(const std::string& s) {
        int best = 0;
        for (int i = 1; i < std::ssize(s); ++i) {
            int k = 0;
            while (i + k < std::ssize(s) && s[i + k] == s[best + k]) ++k;
            if (i + k < std::ssize(s) && s[i + k] > s[best + k]) best = i;
        }
        return s.substr(best);
    }
};
