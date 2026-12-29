#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class ReverseStringTwo {
public:
    std::string reverseStr(const std::string& s, int k) {
        std::string out;
        for (int from = 0, piece = 0; from < std::ssize(s); from += k, ++piece) {
            std::string part = s.substr(from, k);
            if (piece % 2 == 0) std::reverse(part.begin(), part.end());
            out += part;
        }
        return out;
    }
};
