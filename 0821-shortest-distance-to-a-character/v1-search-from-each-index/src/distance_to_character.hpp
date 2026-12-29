#pragma once

#include <iterator>
#include <string>
#include <vector>

class DistanceToCharacter {
public:
    std::vector<int> shortestToChar(const std::string& s, char c) {
        int n = std::ssize(s);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            int d = 0;
            while (!((i - d >= 0 && s[i - d] == c) || (i + d < n && s[i + d] == c))) ++d;
            out[i] = d;
        }
        return out;
    }
};
