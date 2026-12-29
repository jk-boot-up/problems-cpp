#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TrappingRainWater {
public:
    int trap(const std::vector<int>& height) {
        int n = std::ssize(height);
        std::vector<int> leftMax(n);
        std::vector<int> rightMax(n);
        for (int i = 0; i < n; ++i) leftMax[i] = std::max(i > 0 ? leftMax[i - 1] : 0, height[i]);
        for (int i = n - 1; i >= 0; --i) rightMax[i] = std::max(i < n - 1 ? rightMax[i + 1] : 0, height[i]);
        int water = 0;
        for (int i = 0; i < n; ++i) water += std::min(leftMax[i], rightMax[i]) - height[i];
        return water;
    }
};
