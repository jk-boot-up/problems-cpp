#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class DistanceToCharacter {
public:
    std::vector<int> shortestToChar(const std::string& s, char c) {
        int n = std::ssize(s), last = -n;
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            if (s[i] == c) last = i;
            out[i] = i - last;
        }
        last = 2 * n;
        for (int i = n - 1; i >= 0; --i) {
            if (s[i] == c) last = i;
            out[i] = std::min(out[i], last - i);
        }
        return out;
    }
};
