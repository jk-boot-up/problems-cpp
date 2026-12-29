#pragma once

#include <bit>

class StringGameCharacter {
public:
    char kthCharacter(int k) { return static_cast<char>('a' + std::popcount(static_cast<unsigned>(k - 1)) % 26); }
};
