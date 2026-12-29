#pragma once

#include <string>

class FindTheDifference {
public:
    char findTheDifference(const std::string& s, const std::string& t) {
        int x = 0;
        for (char c : s) x ^= c;
        for (char c : t) x ^= c;
        return static_cast<char>(x);
    }
};
