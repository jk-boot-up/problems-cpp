#pragma once

#include <iterator>
#include <vector>

class FlipImage {
public:
    std::vector<std::vector<int>> flipAndInvertImage(const std::vector<std::vector<int>>& image) {
        int n = std::ssize(image);
        std::vector<std::vector<int>> out(n, std::vector<int>(n));
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) out[r][c] = 1 - image[r][n - 1 - c];
        return out;
    }
};
