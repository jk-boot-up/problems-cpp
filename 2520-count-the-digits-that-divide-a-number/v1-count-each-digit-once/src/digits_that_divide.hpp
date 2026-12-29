#pragma once

#include <string>
#include <vector>

class DigitsThatDivide {
public:
    int countDigits(int num) {
        std::vector<int> times(10);
        for (char c : std::to_string(num)) ++times[c - '0'];
        int count = 0;
        for (int d = 1; d < 10; ++d)
            if (times[d] > 0 && num % d == 0) count += times[d];
        return count;
    }
};
