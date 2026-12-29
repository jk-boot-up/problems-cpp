#pragma once

#include <iterator>
#include <vector>

class FlipImage {
public:
    std::vector<std::vector<int>> flipAndInvertImage(std::vector<std::vector<int>> image) {
        for (std::vector<int>& row : image) {
            for (int l = 0, r = std::ssize(row) - 1; l <= r; ++l, --r) {
                int left = row[l];
                row[l] = row[r] ^ 1;
                row[r] = left ^ 1;
            }
        }
        return image;
    }
};
