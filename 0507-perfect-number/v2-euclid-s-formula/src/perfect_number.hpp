#pragma once

#include <vector>

class PerfectNumber {
public:
    bool checkPerfectNumber(int num) {
        for (int p : std::vector<int>{2, 3, 5, 7, 13})
            if ((1 << (p - 1)) * ((1 << p) - 1) == num) return true;
        return false;
    }
};
