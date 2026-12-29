#pragma once

#include <algorithm>
#include <cstdlib>
#include <string>

class FurthestPoint {
public:
    int furthestDistanceFromOrigin(const std::string& moves) { return std::max(walk(moves, 1), walk(moves, -1)); }

private:
    int walk(const std::string& moves, int blank) {
        int position = 0;
        for (char c : moves) position += c == 'R' ? 1 : c == 'L' ? -1 : blank;
        return std::abs(position);
    }
};
