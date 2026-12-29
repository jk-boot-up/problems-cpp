#pragma once

#include <algorithm>
#include <string>

class ValidAnagram {
public:
    bool isAnagram(const std::string& s, const std::string& t) {
        std::string a = s;
        std::string b = t;
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        return a == b;
    }
};
