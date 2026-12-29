#pragma once

#include <iterator>
#include <string>
#include <vector>

class RotatingTheBox {
public:
    std::vector<std::string> rotateTheBox(const std::vector<std::string>& boxGrid) {
        int m = std::ssize(boxGrid), n = std::ssize(boxGrid[0]);
        std::vector<std::string> out(n, std::string(m, '\0'));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c) out[c][m - 1 - r] = boxGrid[r][c];
        for (int r = n - 2; r >= 0; --r) {
            for (int c = 0; c < m; ++c) {
                for (int at = r; at + 1 < n && out[at][c] == '#' && out[at + 1][c] == '.'; ++at) {
                    out[at][c] = '.';
                    out[at + 1][c] = '#';
                }
            }
        }
        return out;
    }
};
