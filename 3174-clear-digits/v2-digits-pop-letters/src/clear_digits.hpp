#pragma once

#include <cctype>
#include <string>

class ClearDigits {
public:
    std::string clearDigits(const std::string& s) {
        std::string letters;
        for (char c : s) {
            if (std::isdigit(c)) letters.pop_back();
            else letters += c;
        }
        return letters;
    }
};
