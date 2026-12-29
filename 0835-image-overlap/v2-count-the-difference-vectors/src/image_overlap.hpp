#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ImageOverlap {
public:
    int largestOverlap(const std::vector<std::vector<int>>& img1, const std::vector<std::vector<int>>& img2) {
        int n = std::ssize(img1), best = 0;
        std::vector<std::vector<int>> a = ones(img1);
        std::vector<std::vector<int>> b = ones(img2);
        std::vector<std::vector<int>> count(2 * n, std::vector<int>(2 * n));
        for (const std::vector<int>& p : a)
            for (const std::vector<int>& q : b) best = std::max(best, ++count[q[0] - p[0] + n][q[1] - p[1] + n]);
        return best;
    }

private:
    std::vector<std::vector<int>> ones(const std::vector<std::vector<int>>& image) {
        std::vector<std::vector<int>> cells;
        for (int r = 0; r < std::ssize(image); ++r)
            for (int c = 0; c < std::ssize(image); ++c)
                if (image[r][c] == 1) cells.push_back({r, c});
        return cells;
    }
};
