#pragma once

#include <vector>

class LexicographicalNumbers {
public:
    std::vector<int> lexicalOrder(int n) {
        std::vector<int> out;
        int cur = 1;
        for (int i = 0; i < n; ++i) {
            out.push_back(cur);
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                ++cur;
            }
        }
        return out;
    }
};
