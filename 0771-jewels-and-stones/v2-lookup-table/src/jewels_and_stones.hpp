#pragma once

#include <string>
#include <vector>

class JewelsAndStones {
public:
    int numJewelsInStones(const std::string& jewels, const std::string& stones) {
        std::vector<bool> isJewel(128);
        for (char c : jewels) isJewel[c] = true;
        int count = 0;
        for (char c : stones)
            if (isJewel[c]) ++count;
        return count;
    }
};
