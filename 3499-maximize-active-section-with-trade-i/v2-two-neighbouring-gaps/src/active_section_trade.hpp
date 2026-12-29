#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class ActiveSectionTrade {
public:
    int maxActiveSectionsAfterTrade(const std::string& s) {
        int ones = 0, before = 0, gain = 0;
        for (int i = 0, j = 0; i < std::ssize(s); i = j) {
            while (j < std::ssize(s) && s[j] == s[i]) ++j;
            if (s[i] == '1') {
                ones += j - i;
                continue;
            }
            if (before > 0) gain = std::max(gain, before + j - i);
            before = j - i;
        }
        return ones + gain;
    }
};
