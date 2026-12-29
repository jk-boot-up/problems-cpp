#pragma once

#include <string>
#include <vector>

class ZigzagConversion {
public:
    std::string convert(const std::string& s, int numRows) {
        if (numRows == 1) return s;
        std::vector<std::string> grid(numRows, std::string(s.size(), '\0'));
        int r = 0, c = 0;
        bool down = true;
        for (char letter : s) {
            grid[r][c] = letter;
            if (r == numRows - 1) down = false;
            else if (r == 0) down = true;
            if (down) {
                ++r;
            } else {
                --r;
                ++c;
            }
        }
        std::string out;
        for (const std::string& row : grid)
            for (char letter : row)
                if (letter != 0) out += letter;
        return out;
    }
};
