#pragma once

#include <string>

class JewelsAndStones {
public:
    int numJewelsInStones(const std::string& jewels, const std::string& stones) {
        int count = 0;
        for (char stone : stones)
            if (static_cast<int>(jewels.find(stone)) >= 0) ++count;
        return count;
    }
};
