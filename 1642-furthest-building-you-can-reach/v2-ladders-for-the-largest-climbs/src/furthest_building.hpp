#pragma once

#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class FurthestBuilding {
public:
    int furthestBuilding(const std::vector<int>& heights, int bricks, int ladders) {
        std::priority_queue<int, std::vector<int>, std::greater<>> onLadders;
        for (int i = 0; i + 1 < std::ssize(heights); ++i) {
            int climb = heights[i + 1] - heights[i];
            if (climb <= 0) continue;
            onLadders.push(climb);
            if (std::ssize(onLadders) > ladders) {
                bricks -= onLadders.top();
                onLadders.pop();
            }
            if (bricks < 0) return i;
        }
        return std::ssize(heights) - 1;
    }
};
