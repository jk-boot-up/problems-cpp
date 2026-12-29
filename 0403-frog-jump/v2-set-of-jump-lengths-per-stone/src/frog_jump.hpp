#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class FrogJump {
public:
    bool canCross(const std::vector<int>& stones) {
        int n = std::ssize(stones);
        MyHashMap<int, int> index;
        for (int i = 0; i < n; ++i) index[stones[i]] = i;
        std::vector<std::vector<bool>> lands(n,
                                             std::vector<bool>(n + 1));  // lands[i][k]: a jump of k can land on stone i
        lands[0][0] = true;
        for (int i = 0; i < n; ++i) {
            for (int k = 0; k <= i; ++k) {
                if (!lands[i][k]) continue;
                for (int next = std::max(1, k - 1); next <= k + 1; ++next) {
                    std::optional<int> j = index.get(stones[i] + next);
                    if (j.has_value()) lands[*j][next] = true;
                }
            }
        }
        for (bool b : lands[n - 1])
            if (b) return true;
        return false;
    }
};
