#pragma once

#include <iterator>
#include <string>
#include <utility>

class PushDominoes {
public:
    std::string pushDominoes(const std::string& dominoes) {
        std::string now = dominoes;
        for (bool changed = true; changed;) {
            changed = false;
            std::string next = now;
            for (int i = 0; i < std::ssize(now); ++i) {
                if (now[i] != '.') continue;
                bool fromLeft = i > 0 && now[i - 1] == 'R', fromRight = i + 1 < std::ssize(now) && now[i + 1] == 'L';
                if (fromLeft == fromRight) continue;
                next[i] = fromLeft ? 'R' : 'L';
                changed = true;
            }
            now = std::move(next);
        }
        return now;
    }
};
