#pragma once

#include <vector>

#include "my_hash_map.hpp"

class MostStonesRemoved {
    MyHashMap<int, int> parent;
    int groups = 0;

public:
    int removeStones(const std::vector<std::vector<int>>& stones) {
        parent.clear();
        groups = 0;
        for (const std::vector<int>& s : stones) {
            int a = find(s[0]), b = find(~s[1]);  // ~column never equals a row
            if (a == b) continue;
            parent[a] = b;
            --groups;
        }
        return static_cast<int>(stones.size()) - groups;
    }

private:
    int find(int x) {
        if (parent.putIfAbsent(x, x)) ++groups;
        while (parent.at(x) != x) {
            parent[x] = parent.at(parent.at(x));
            x = parent.at(x);
        }
        return x;
    }
};
