#pragma once

#include <algorithm>
#include <string>

class MaxNestingDepth {
public:
    int maxDepth(const std::string& s) {
        int depth = 0, best = 0;
        for (char c : s) {
            if (c == '(') best = std::max(best, ++depth);
            else if (c == ')') --depth;
        }
        return best;
    }
};
