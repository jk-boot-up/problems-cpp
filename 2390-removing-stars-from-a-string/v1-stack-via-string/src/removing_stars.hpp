#pragma once

#include <string>

class RemovingStars {
public:
    std::string removeStars(const std::string& s) {
        std::string sb;
        for (char c : s) {
            if (c == '*') sb.pop_back();
            else sb += c;
        }
        return sb;
    }
};
