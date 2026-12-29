#pragma once

#include <algorithm>
#include <string>

class RearrangeBinaryString {
public:
    int secondsToRemoveOccurrences(const std::string& s) {
        int zeros = 0, time = 0;
        for (char c : s) {
            if (c == '0') ++zeros;
            else if (zeros > 0) time = std::max(time + 1, zeros);
        }
        return time;
    }
};
