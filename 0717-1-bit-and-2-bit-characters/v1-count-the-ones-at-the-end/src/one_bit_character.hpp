#pragma once

#include <iterator>
#include <vector>

class OneBitCharacter {
public:
    bool isOneBitCharacter(const std::vector<int>& bits) {
        int i = std::ssize(bits) - 2;
        while (i >= 0 && bits[i] == 1) --i;
        return (std::ssize(bits) - i) % 2 == 0;
    }
};
