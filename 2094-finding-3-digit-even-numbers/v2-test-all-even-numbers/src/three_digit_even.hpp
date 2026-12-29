#pragma once

#include <vector>

class ThreeDigitEven {
public:
    std::vector<int> findEvenNumbers(const std::vector<int>& digits) {
        std::vector<int> count(10);
        for (int d : digits) ++count[d];
        std::vector<int> out;
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            --count[a];
            --count[b];
            --count[c];
            if (count[a] >= 0 && count[b] >= 0 && count[c] >= 0) out.push_back(x);
            ++count[a];
            ++count[b];
            ++count[c];
        }
        return out;
    }
};
