#pragma once

#include <vector>

class GrayCode {
public:
    std::vector<int> grayCode(int n) {
        std::vector<int> out;
        for (int i = 0; i < (1 << n); ++i) out.push_back(i ^ (i >> 1));
        return out;
    }
};
