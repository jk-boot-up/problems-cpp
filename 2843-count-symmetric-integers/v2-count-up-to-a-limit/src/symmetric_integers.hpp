#pragma once

#include <algorithm>

class SymmetricIntegers {
public:
    int countSymmetricIntegers(int low, int high) { return upTo(high) - upTo(low - 1); }

private:
    int upTo(int x) {
        int total = std::min(x, 99) / 11, left = x / 100;
        for (int half = 10; half < std::min(left, 100); ++half) {
            int s = digitSum(half);
            total += s <= 9 ? s + 1 : 19 - s;
        }
        if (left >= 10 && left < 100)
            for (int right = 0; right <= x % 100; ++right)
                if (digitSum(right) == digitSum(left)) ++total;
        return total;
    }

    int digitSum(int half) { return half / 10 + half % 10; }
};
