#pragma once

#include <cstdlib>
#include <string>

class FurthestPoint {
public:
    int furthestDistanceFromOrigin(const std::string& moves) {
        int position = 0, blanks = 0;
        for (char c : moves) {
            if (c == 'R') ++position;
            else if (c == 'L') --position;
            else ++blanks;
        }
        return std::abs(position) + blanks;
    }
};
