#pragma once

#include <iterator>
#include <queue>

class CircularGameWinner {
public:
    int findTheWinner(int n, int k) {
        std::queue<int> circle;
        for (int i = 1; i <= n; ++i) circle.push(i);
        while (std::ssize(circle) > 1) {
            for (int i = 1; i < k; ++i) {
                const int front = circle.front();
                circle.pop();
                circle.push(front);
            }
            circle.pop();
        }
        return circle.front();
    }
};
