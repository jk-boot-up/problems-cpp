#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ImageOverlap {
public:
    int largestOverlap(const std::vector<std::vector<int>>& img1, const std::vector<std::vector<int>>& img2) {
        int n = std::ssize(img1), best = 0;
        for (int dy = -n + 1; dy < n; ++dy) {
            for (int dx = -n + 1; dx < n; ++dx) {
                int overlap = 0;
                for (int r = std::max(0, -dy); r < std::min(n, n - dy); ++r)
                    for (int c = std::max(0, -dx); c < std::min(n, n - dx); ++c)
                        overlap += img1[r][c] & img2[r + dy][c + dx];
                best = std::max(best, overlap);
            }
        }
        return best;
    }
};
