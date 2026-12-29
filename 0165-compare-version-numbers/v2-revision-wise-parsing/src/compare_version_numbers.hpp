#pragma once

#include <iterator>
#include <string>

class CompareVersionNumbers {
public:
    int compareVersion(const std::string& version1, const std::string& version2) {
        int i = 0, j = 0;
        while (i < std::ssize(version1) || j < std::ssize(version2)) {
            int a = 0, b = 0;
            while (i < std::ssize(version1) && version1[i] != '.') a = a * 10 + (version1[i++] - '0');
            while (j < std::ssize(version2) && version2[j] != '.') b = b * 10 + (version2[j++] - '0');
            if (a != b) return a < b ? -1 : 1;
            ++i;
            ++j;
        }
        return 0;
    }
};
