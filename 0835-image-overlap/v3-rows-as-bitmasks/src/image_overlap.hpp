#pragma once

#include <algorithm>
#include <bit>
#include <iterator>
#include <vector>

class ImageOverlap {
public:
    int largestOverlap(const std::vector<std::vector<int>>& img1, const std::vector<std::vector<int>>& img2) {
        int n = std::ssize(img1), mask = (1 << n) - 1, best = 0;
        std::vector<int> a = rows(img1);
        std::vector<int> b = rows(img2);
        for (int dy = -n + 1; dy < n; ++dy) {
            for (int dx = -n + 1; dx < n; ++dx) {
                int overlap = 0;
                for (int r = std::max(0, -dy); r < std::min(n, n - dy); ++r) {
                    int shifted = dx < 0 ? (a[r] << -dx) & mask : a[r] >> dx;
                    overlap += std::popcount(static_cast<unsigned>(shifted & b[r + dy]));
                }
                best = std::max(best, overlap);
            }
        }
        return best;
    }

private:
    std::vector<int> rows(const std::vector<std::vector<int>>& image) {
        std::vector<int> rows(image.size());
        for (int r = 0; r < std::ssize(rows); ++r)
            for (int cell : image[r]) rows[r] = (rows[r] << 1) | cell;
        return rows;
    }
};
