#pragma once

#include <iterator>
#include <string>

class DominantOnes {
public:
    int numberOfSubstrings(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            long long zeros = 0, ones = 0;
            for (int j = i; j < std::ssize(s); ++j) {
                if (s[j] == '0') ++zeros;
                else ++ones;
                if (ones >= zeros * zeros) ++total;
            }
        }
        return total;
    }
};
