#pragma once

#include <iterator>
#include <string>

class RemoveDigit {
public:
    std::string removeDigit(const std::string& number, char digit) {
        std::string best = "";
        for (int i = 0; i < std::ssize(number); ++i) {
            if (number[i] != digit) continue;
            std::string candidate = number.substr(0, i) + number.substr(i + 1);
            if (candidate.compare(best) > 0) best = candidate;
        }
        return best;
    }
};
