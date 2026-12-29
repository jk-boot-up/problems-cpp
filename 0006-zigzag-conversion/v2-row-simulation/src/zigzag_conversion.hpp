#pragma once

#include <iterator>
#include <string>
#include <vector>

class ZigzagConversion {
public:
    std::string convert(const std::string& s, int numRows) {
        if (numRows == 1 || numRows >= std::ssize(s)) {
            return s;
        }
        std::vector<std::string> rows(numRows);
        for (int i = 0; i < numRows; ++i) {
            rows[i] = std::string();
        }
        int row = 0, step = 1;
        for (char c : s) {
            rows[row] += c;
            if (row == 0) {
                step = 1;
            } else if (row == numRows - 1) {
                step = -1;
            }
            row += step;
        }
        std::string out;
        for (const std::string& r : rows) {
            out += r;
        }
        return out;
    }
};
