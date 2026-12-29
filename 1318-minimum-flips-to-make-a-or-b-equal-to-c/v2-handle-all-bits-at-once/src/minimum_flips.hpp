#pragma once

#include <bit>

class MinimumFlips {
public:
    int minFlips(int a, int b, int c) {
        return std::popcount(static_cast<unsigned>((a | b) ^ c)) + std::popcount(static_cast<unsigned>(a & b & ~c));
    }
};
