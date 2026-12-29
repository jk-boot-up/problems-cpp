#pragma once

#include <iterator>
#include <string>
#include <vector>

class RotatingTheBox {
public:
    std::vector<std::string> rotateTheBox(const std::vector<std::string>& boxGrid) {
        int m = std::ssize(boxGrid), n = std::ssize(boxGrid[0]);
        std::vector<std::string> out(n, std::string(m, '.'));
        for (int r = 0; r < m; ++r) {
            int free = n - 1;
            for (int c = n - 1; c >= 0; --c) {
                if (boxGrid[r][c] == '#') out[free--][m - 1 - r] = '#';
                if (boxGrid[r][c] == '*') {
                    out[c][m - 1 - r] = '*';
                    free = c - 1;
                }
            }
        }
        return out;
    }
};
