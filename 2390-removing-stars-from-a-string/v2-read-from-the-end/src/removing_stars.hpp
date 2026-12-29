#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class RemovingStars {
public:
    std::string removeStars(const std::string& s) {
        std::string out;
        int stars = 0;
        for (int i = std::ssize(s) - 1; i >= 0; --i) {
            if (s[i] == '*') ++stars;
            else if (stars > 0) --stars;
            else out += s[i];
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
