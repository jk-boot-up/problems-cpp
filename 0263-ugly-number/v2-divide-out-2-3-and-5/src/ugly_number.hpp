#pragma once

#include <vector>

class UglyNumber {
public:
    bool isUgly(int n) {
        if (n <= 0) return false;
        for (int p : std::vector<int>{2, 3, 5})
            while (n % p == 0) n /= p;
        return n == 1;
    }
};
