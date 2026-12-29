#pragma once

#include <vector>

class ThreeDigitEven {
public:
    int totalNumbers(const std::vector<int>& digits) {
        std::vector<int> stock(10);
        for (int d : digits) ++stock[d];
        int count = 0;
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            --stock[a];
            --stock[b];
            --stock[c];
            if (stock[a] >= 0 && stock[b] >= 0 && stock[c] >= 0) ++count;
            ++stock[a];
            ++stock[b];
            ++stock[c];
        }
        return count;
    }
};
