#pragma once

#include <vector>

class MaximumPopulationYear {
public:
    int maximumPopulation(const std::vector<std::vector<int>>& logs) {
        std::vector<int> change(101);
        for (const std::vector<int>& p : logs) {
            ++change[p[0] - 1950];
            --change[p[1] - 1950];
        }
        int best = 0, year = 0, alive = 0;
        for (int i = 0; i < 101; ++i) {
            alive += change[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
};
