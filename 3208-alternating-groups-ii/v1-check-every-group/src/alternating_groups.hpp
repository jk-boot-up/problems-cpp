#pragma once

#include <iterator>
#include <vector>

class AlternatingGroups {
public:
    int numberOfAlternatingGroups(const std::vector<int>& colors, int k) {
        int n = std::ssize(colors), groups = 0;
        for (int i = 0; i < n; ++i) {
            int length = 1;
            while (length < k && colors[(i + length) % n] != colors[(i + length - 1) % n]) ++length;
            if (length == k) ++groups;
        }
        return groups;
    }
};
