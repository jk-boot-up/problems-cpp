#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class DefuseTheBomb {
public:
    std::vector<int> decrypt(const std::vector<int>& code, int k) {
        int n = std::ssize(code), sum = 0;
        std::vector<int> out(n);
        int from = k > 0 ? 1 : n + k, size = std::abs(k);
        for (int i = 0; i < size; ++i) sum += code[(from + i) % n];
        for (int i = 0; i < n; ++i) {
            out[i] = sum;
            sum += code[(from + size + i) % n] - code[(from + i) % n];
        }
        return out;
    }
};
