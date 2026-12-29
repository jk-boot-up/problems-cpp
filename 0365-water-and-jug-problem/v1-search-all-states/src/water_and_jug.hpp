#pragma once

#include <algorithm>
#include <queue>
#include <utility>
#include <vector>

class WaterAndJug {
public:
    bool canMeasureWater(int x, int y, int target) {
        std::vector<std::vector<bool>> seen(x + 1, std::vector<bool>(y + 1));
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        seen[0][0] = true;
        while (!queue.empty()) {
            std::vector<int> s = std::move(queue.front());
            queue.pop();
            int a = s[0], b = s[1];
            if (a + b == target) return true;
            int right = std::min(a, y - b), left = std::min(b, x - a);
            std::vector<std::vector<int>> next = {
                {x, b}, {a, y}, {0, b}, {a, 0}, {a - right, b + right}, {a + left, b - left}};
            for (const std::vector<int>& t : next) {
                if (seen[t[0]][t[1]]) continue;
                seen[t[0]][t[1]] = true;
                queue.push(t);
            }
        }
        return false;
    }
};
