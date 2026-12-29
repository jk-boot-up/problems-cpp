#pragma once

#include <iterator>
#include <vector>

class AdjacentSameColor {
public:
    std::vector<int> colorTheArray(int n, const std::vector<std::vector<int>>& queries) {
        // a 0 on both sides
        std::vector<int> color(n + 2);
        std::vector<int> out(queries.size());
        int same = 0;
        for (int q = 0; q < std::ssize(queries); ++q) {
            int i = queries[q][0] + 1;
            same -= matches(color, i);
            color[i] = queries[q][1];
            same += matches(color, i);
            out[q] = same;
        }
        return out;
    }

private:
    int matches(const std::vector<int>& color, int i) {
        if (color[i] == 0) return 0;
        return (color[i - 1] == color[i] ? 1 : 0) + (color[i + 1] == color[i] ? 1 : 0);
    }
};
