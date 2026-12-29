#pragma once

#include <utility>
#include <vector>

class EliminationGame {
public:
    int lastRemaining(int n) {
        std::vector<int> list(n);
        for (int i = 0; i < n; ++i) list[i] = i + 1;
        int count = n;
        while (count > 1) {
            count /= 2;
            std::vector<int> next(count);  // written in reverse, so the next round starts on the left again
            for (int i = 0; i < count; ++i) next[count - 1 - i] = list[2 * i + 1];
            list = std::move(next);
        }
        return list[0];
    }
};
