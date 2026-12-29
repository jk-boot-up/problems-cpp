#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class FindTheDifference {
public:
    char findTheDifference(const std::string& s, const std::string& t) {
        std::string a = s;
        std::string b = t;
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        for (int i = 0; i < std::ssize(a); ++i)
            if (a[i] != b[i]) return b[i];
        return b.back();
    }
};
