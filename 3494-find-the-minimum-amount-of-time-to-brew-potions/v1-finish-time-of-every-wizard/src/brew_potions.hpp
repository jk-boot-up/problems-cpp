#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BrewPotions {
public:
    long long minTime(const std::vector<int>& skill, const std::vector<int>& mana) {
        int n = std::ssize(skill);
        std::vector<long long> done(n);
        for (int m : mana) {
            long long t = 0;
            for (int i = 0; i < n; ++i) t = std::max(t, done[i]) + static_cast<long long>(skill[i]) * m;
            done[n - 1] = t;
            for (int i = n - 2; i >= 0; --i) done[i] = done[i + 1] - static_cast<long long>(skill[i + 1]) * m;
        }
        return done[n - 1];
    }
};
