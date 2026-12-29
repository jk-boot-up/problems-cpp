#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RabbitsInForest {
public:
    int numRabbits(std::vector<int> answers) {
        std::sort(answers.begin(), answers.end());
        int rabbits = 0;
        for (int i = 0; i < std::ssize(answers);) {
            int x = answers[i], end = i + x + 1;
            rabbits += x + 1;
            while (i < std::ssize(answers) && i < end && answers[i] == x) ++i;
        }
        return rabbits;
    }
};
