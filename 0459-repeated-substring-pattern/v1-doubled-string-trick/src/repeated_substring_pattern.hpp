#pragma once

#include <string>

class RepeatedSubstringPattern {
public:
    bool repeatedSubstringPattern(const std::string& s) {
        std::string doubled = s + s;
        return doubled.substr(1, doubled.size() - 2).find(s) != std::string::npos;
    }
};
