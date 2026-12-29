#pragma once

#include <algorithm>
#include <string>

class MaximumGain {
public:
    int maximumGain(const std::string& s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int high = std::max(x, y), low = std::min(x, y), open = 0, rest = 0, gain = 0;
        for (char c : s) {
            if (c == first) ++open;
            else if (c == second) {
                if (open > 0) {
                    --open;
                    gain += high;
                } else ++rest;
            } else {
                gain += low * std::min(open, rest);
                open = rest = 0;
            }
        }
        return gain + low * std::min(open, rest);
    }
};
