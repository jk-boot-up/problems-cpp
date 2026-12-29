#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BrewPotions {
public:
    long long minTime(const std::vector<int>& skill, const std::vector<int>& mana) {
        long long start = 0, sum = 0;
        for (int s : skill) sum += s;
        for (int j = 1; j < std::ssize(mana); ++j) {
            long long before = 0, wait = 0;
            for (int s : skill) {
                wait = std::max(wait, (before + s) * mana[j - 1] - before * mana[j]);
                before += s;
            }
            start += wait;
        }
        return start + sum * mana.back();
    }
};
