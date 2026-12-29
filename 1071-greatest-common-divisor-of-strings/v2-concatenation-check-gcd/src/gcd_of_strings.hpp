#pragma once

#include <string>

class GcdOfStrings {
public:
    std::string gcdOfStrings(const std::string& str1, const std::string& str2) {
        if ((str1 + str2) != (str2 + str1)) return "";
        return str1.substr(0, gcd(static_cast<int>(str1.size()), static_cast<int>(str2.size())));
    }

private:
    static int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
