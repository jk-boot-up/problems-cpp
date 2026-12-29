#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class BrokenCalculator {
public:
    int brokenCalc(int startValue, int target) {
        int limit = std::max(startValue, 2 * target);
        std::vector<bool> seen(limit + 1);
        std::queue<int> queue;
        queue.push(startValue);
        seen[startValue] = true;
        for (int steps = 0;; ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                int x = queue.front();
                queue.pop();
                if (x == target) return steps;
                for (int y : std::vector<int>{2 * x, x - 1}) {
                    if (y < 1 || y > limit || seen[y]) continue;
                    seen[y] = true;
                    queue.push(y);
                }
            }
        }
    }
};
