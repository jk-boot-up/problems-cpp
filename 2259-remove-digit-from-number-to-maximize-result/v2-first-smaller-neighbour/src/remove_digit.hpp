#pragma once

#include <iterator>
#include <string>

class RemoveDigit {
public:
    std::string removeDigit(const std::string& number, char digit) {
        int cut = -1;
        for (int i = 0; i < std::ssize(number); ++i) {
            if (number[i] != digit) continue;
            cut = i;
            if (i + 1 < std::ssize(number) && number[i + 1] > digit) break;
        }
        return number.substr(0, cut) + number.substr(cut + 1);
    }
};
