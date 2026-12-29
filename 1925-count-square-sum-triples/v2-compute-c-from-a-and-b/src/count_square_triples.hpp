#pragma once

#include <cmath>

class CountSquareTriples {
public:
    int countTriples(int n) {
        int count = 0;
        for (int a = 1; a <= n; ++a) {
            for (int b = a + 1; a * a + b * b <= n * n; ++b) {
                int c = static_cast<int>(std::llround(std::sqrt(a * a + b * b)));
                if (c * c == a * a + b * b) count += 2;
            }
        }
        return count;
    }
};
