#pragma once

#include <iterator>
#include <string>
#include <vector>

class MoveAllBalls {
public:
    std::vector<int> minOperations(const std::string& boxes) {
        int n = std::ssize(boxes);
        std::vector<int> out(n);
        for (int i = 0, balls = 0, cost = 0; i < n; ++i) {
            out[i] += cost;
            balls += boxes[i] - '0';
            cost += balls;
        }
        for (int i = n - 1, balls = 0, cost = 0; i >= 0; --i) {
            out[i] += cost;
            balls += boxes[i] - '0';
            cost += balls;
        }
        return out;
    }
};
