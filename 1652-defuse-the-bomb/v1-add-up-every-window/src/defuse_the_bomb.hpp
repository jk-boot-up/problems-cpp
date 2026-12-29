#pragma once

#include <iterator>
#include <vector>

class DefuseTheBomb {
public:
    std::vector<int> decrypt(const std::vector<int>& code, int k) {
        int n = std::ssize(code), step = (k > 0) - (k < 0);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i)
            for (int j = step; j != k + step && k != 0; j += step) out[i] += code[(i + j + n) % n];
        return out;
    }
};
