#pragma once

#include <iterator>
#include <vector>

class AdjacentSameColor {
public:
    std::vector<int> colorTheArray(int n, const std::vector<std::vector<int>>& queries) {
        std::vector<int> color(n);
        std::vector<int> out(queries.size());
        for (int q = 0; q < std::ssize(queries); ++q) {
            color[queries[q][0]] = queries[q][1];
            for (int i = 1; i < n; ++i)
                if (color[i] != 0 && color[i] == color[i - 1]) ++out[q];
        }
        return out;
    }
};
