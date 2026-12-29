#pragma once

#include <random>

class Rand10FromRand7 {
    std::mt19937 random{std::random_device{}()};

public:
    int rand10() {
        int x;
        do x = 7 * (rand7() - 1) + rand7();
        while (x > 40);
        return x % 10 + 1;
    }

    int rand7() { return std::uniform_int_distribution<int>(0, 6)(random) + 1; }
};
