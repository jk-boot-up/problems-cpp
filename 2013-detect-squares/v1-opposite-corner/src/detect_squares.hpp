#pragma once

#include <cstdlib>
#include <vector>

#include "my_hash_map.hpp"

class DetectSquares {
    std::vector<std::vector<int>> points;
    MyHashMap<int, int> at;

public:
    DetectSquares() {}

    void add(const std::vector<int>& point) {
        points.push_back(point);
        ++at[1001 * point[0] + point[1]];
    }

    int count(const std::vector<int>& point) {
        int total = 0;
        for (const std::vector<int>& p : points) {
            if (p[0] == point[0] || std::abs(p[0] - point[0]) != std::abs(p[1] - point[1])) continue;
            total += at.getOrDefault(1001 * p[0] + point[1], 0) * at.getOrDefault(1001 * point[0] + p[1], 0);
        }
        return total;
    }
};
