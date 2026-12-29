#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TrappingRainWater {
public:
    int trap(const std::vector<int>& height) {
        int l = 0, r = std::ssize(height) - 1, leftMax = 0, rightMax = 0, water = 0;
        while (l < r) {
            leftMax = std::max(leftMax, height[l]);
            rightMax = std::max(rightMax, height[r]);
            if (leftMax < rightMax) {
                water += leftMax - height[l++];
            } else {
                water += rightMax - height[r--];
            }
        }
        return water;
    }
};
