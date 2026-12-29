#pragma once

#include <vector>

class HeightChecker {
public:
    int heightChecker(const std::vector<int>& heights) {
        std::vector<int> count(101);
        for (int h : heights) ++count[h];
        int wrong = 0, expected = 0;
        for (int h : heights) {
            while (count[expected] == 0) ++expected;
            if (h != expected) ++wrong;
            --count[expected];
        }
        return wrong;
    }
};
