#pragma once

#include <iterator>
#include <vector>

class AlternatingGroups {
public:
    int numberOfAlternatingGroups(const std::vector<int>& colors, int k) {
        int n = std::ssize(colors), run = 1, groups = 0;
        for (int i = 1; i < n + k - 1; ++i) {
            run = colors[i % n] != colors[(i - 1) % n] ? run + 1 : 1;
            if (run >= k) ++groups;
        }
        return groups;
    }
};
