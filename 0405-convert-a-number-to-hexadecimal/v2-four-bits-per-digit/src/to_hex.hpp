#pragma once

#include <algorithm>
#include <string>

class ToHex {
public:
    std::string toHex(int num) {
        if (num == 0) return "0";
        std::string out;
        for (; num != 0; num = static_cast<int>(static_cast<unsigned>(num) >> 4))
            out += std::string("0123456789abcdef")[num & 15];
        std::reverse(out.begin(), out.end());
        return out;
    }
};
