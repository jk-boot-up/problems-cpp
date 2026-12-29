#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class CompareVersionNumbers {
public:
    int compareVersion(const std::string& version1, const std::string& version2) {
        std::vector<std::string> a = split(version1, '.');
        std::vector<std::string> b = split(version2, '.');
        for (int i = 0; i < std::max(static_cast<int>(a.size()), static_cast<int>(b.size())); ++i) {
            int x = i < std::ssize(a) ? std::stoi(a[i]) : 0;
            int y = i < std::ssize(b) ? std::stoi(b[i]) : 0;
            if (x != y) return (x > y) - (x < y);
        }
        return 0;
    }
};
