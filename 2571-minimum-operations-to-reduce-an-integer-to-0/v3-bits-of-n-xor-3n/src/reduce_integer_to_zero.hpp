#pragma once

#include <bit>

class ReduceIntegerToZero {
public:
    int minOperations(int n) { return std::popcount(static_cast<unsigned>(n ^ (3 * n))); }
};
