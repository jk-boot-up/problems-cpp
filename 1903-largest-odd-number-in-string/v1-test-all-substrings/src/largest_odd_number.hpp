#pragma once

#include <iterator>
#include <string>

class LargestOddNumber {
public:
    std::string largestOddNumber(const std::string& num) {
        std::string best = "";
        for (int i = 0; i < std::ssize(num); ++i) {
            if (num[i] == '0') continue;
            for (int j = i; j < std::ssize(num); ++j) {
                if ((num[j] - '0') % 2 == 0) continue;
                std::string part = num.substr(i, j + 1 - i);
                if (std::ssize(part) > std::ssize(best) ||
                    (std::ssize(part) == std::ssize(best) && part.compare(best) > 0))
                    best = part;
            }
        }
        return best;
    }
};
