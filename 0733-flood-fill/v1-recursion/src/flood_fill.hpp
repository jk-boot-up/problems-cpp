#pragma once

#include <iterator>
#include <vector>

class FloodFill {
public:
    std::vector<std::vector<int>> floodFill(std::vector<std::vector<int>> image, int sr, int sc, int color) {
        if (image[sr][sc] != color) fill(image, sr, sc, image[sr][sc], color);
        return image;
    }

private:
    void fill(std::vector<std::vector<int>>& image, int r, int c, int old, int color) {
        if (r < 0 || c < 0 || r == std::ssize(image) || c == std::ssize(image[0]) || image[r][c] != old) return;
        image[r][c] = color;
        fill(image, r - 1, c, old, color);
        fill(image, r + 1, c, old, color);
        fill(image, r, c - 1, old, color);
        fill(image, r, c + 1, old, color);
    }
};
