#pragma once

#include <cstdlib>
#include <iterator>
#include <string>
#include <vector>

class MoveAllBalls {
public:
    std::vector<int> minOperations(const std::string& boxes) {
        int n = std::ssize(boxes);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (boxes[j] == '1') out[i] += std::abs(i - j);
        return out;
    }
};
