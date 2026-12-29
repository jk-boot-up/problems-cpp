#pragma once

#include <vector>

class MaximumPopulationYear {
public:
    int maximumPopulation(const std::vector<std::vector<int>>& logs) {
        int best = 0, year = 0;
        for (const std::vector<int>& candidate : logs) {
            int alive = 0, y = candidate[0];
            for (const std::vector<int>& p : logs)
                if (p[0] <= y && y < p[1]) ++alive;
            if (alive > best || (alive == best && y < year)) {
                best = alive;
                year = y;
            }
        }
        return year;
    }
};
