#pragma once

#include <iterator>
#include <vector>

class OneBitCharacter {
public:
    bool isOneBitCharacter(const std::vector<int>& bits) {
        int i = 0;
        while (i < std::ssize(bits) - 1) i += bits[i] + 1;
        return i == std::ssize(bits) - 1;
    }
};
