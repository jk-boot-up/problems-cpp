#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class DiagonalTraverseII {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& nums) {
        std::vector<int> out;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            int r = cell[0], c = cell[1];
            out.push_back(nums[r][c]);
            if (c == 0 && r + 1 < std::ssize(nums)) queue.push({r + 1, 0});
            if (c + 1 < std::ssize(nums[r])) queue.push({r, c + 1});
        }
        return out;
    }
};
