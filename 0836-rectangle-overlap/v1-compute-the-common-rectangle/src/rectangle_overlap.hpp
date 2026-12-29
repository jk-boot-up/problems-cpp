#pragma once

#include <algorithm>
#include <vector>

class RectangleOverlap {
public:
    bool isRectangleOverlap(const std::vector<int>& rec1, const std::vector<int>& rec2) {
        int left = std::max(rec1[0], rec2[0]), right = std::min(rec1[2], rec2[2]);
        int bottom = std::max(rec1[1], rec2[1]), top = std::min(rec1[3], rec2[3]);
        return left < right && bottom < top;
    }
};
