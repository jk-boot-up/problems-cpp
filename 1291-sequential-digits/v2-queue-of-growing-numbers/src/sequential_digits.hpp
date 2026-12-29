#pragma once

#include <queue>
#include <vector>

class SequentialDigits {
public:
    std::vector<int> sequentialDigits(int low, int high) {
        std::vector<int> out;
        std::queue<int> queue;
        queue.push(1);
        queue.push(2);
        queue.push(3);
        queue.push(4);
        queue.push(5);
        queue.push(6);
        queue.push(7);
        queue.push(8);
        queue.push(9);
        while (!queue.empty()) {
            int x = queue.front();
            queue.pop();
            int last = x % 10;
            if (x >= low && x <= high) out.push_back(x);
            if (last < 9) queue.push(10 * x + last + 1);
        }
        return out;
    }
};
