#pragma once

#include <iterator>
#include <vector>

class GrayCode {
public:
    std::vector<int> grayCode(int n) {
        std::vector<int> codes = {0};
        for (int bit = 1; bit < 1 << n; bit <<= 1)
            for (int i = std::ssize(codes) - 1; i >= 0; --i) codes.push_back(codes[i] | bit);
        return codes;
    }
};
