#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumInvitations {
public:
    int maximumInvitations(const std::vector<int>& favorite) {
        int n = std::ssize(favorite), longest = 0, pairs = 0;
        std::vector<int> chain(n);
        std::vector<int> seenBy(n);
        for (int start = 0; start < n; ++start) {
            int at = start, steps = 0;
            while (seenBy[at] != start + 1 && favorite[favorite[at]] != at) {
                seenBy[at] = start + 1;
                at = favorite[at];
                ++steps;
            }
            if (favorite[favorite[at]] == at) chain[at] = std::max(chain[at], steps + 1);
            else if (at == start) longest = std::max(longest, steps);
        }
        for (int length : chain) pairs += length;
        return std::max(longest, pairs);
    }
};
