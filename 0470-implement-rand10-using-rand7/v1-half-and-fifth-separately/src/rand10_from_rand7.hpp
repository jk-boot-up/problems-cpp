#pragma once

#include <random>

class Rand10FromRand7 {
    std::mt19937 random{std::random_device{}()};

public:
    int rand10() {
        int coin, five;
        do coin = rand7();
        while (coin == 7);
        do five = rand7();
        while (five > 5);
        return coin % 2 == 0 ? five + 5 : five;
    }

    int rand7() { return std::uniform_int_distribution<int>(0, 6)(random) + 1; }
};
