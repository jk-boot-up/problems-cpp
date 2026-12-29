#pragma once

#include <string>
#include <vector>

class RobotReturnToOrigin {
public:
    bool judgeCircle(const std::string& moves) {
        std::vector<int> count(128);
        for (char c : moves) ++count[c];
        return count['U'] == count['D'] && count['L'] == count['R'];
    }
};
