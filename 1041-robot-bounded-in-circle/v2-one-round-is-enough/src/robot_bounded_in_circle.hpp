#pragma once

#include <string>

class RobotBoundedInCircle {
public:
    bool isRobotBounded(const std::string& instructions) {
        int x = 0, y = 0, dx = 0, dy = 1;
        for (char c : instructions) {
            if (c == 'G') {
                x += dx;
                y += dy;
            } else {
                int turn = c == 'L' ? 1 : -1, old = dx;
                dx = -dy * turn;
                dy = old * turn;
            }
        }
        return (x == 0 && y == 0) || dy != 1;
    }
};
