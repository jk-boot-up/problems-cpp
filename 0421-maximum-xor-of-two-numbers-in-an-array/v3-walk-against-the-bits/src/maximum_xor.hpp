#pragma once

#include <algorithm>
#include <vector>

class MaximumXor {
public:
    int findMaximumXOR(const std::vector<int>& nums) {
        std::vector<std::vector<int>> child(31 * nums.size() + 1, std::vector<int>(2));
        int size = 1, best = 0;
        for (int x : nums) {
            int node = 0;
            for (int b = 30; b >= 0; --b) {
                int bit = (x >> b) & 1;
                if (child[node][bit] == 0) child[node][bit] = size++;
                node = child[node][bit];
            }
            int partner = 0, xor_ = 0;
            for (int b = 30; b >= 0; --b) {
                int wanted = 1 - ((x >> b) & 1);
                if (child[partner][wanted] != 0) {
                    xor_ |= 1 << b;
                    partner = child[partner][wanted];
                } else partner = child[partner][1 - wanted];
            }
            best = std::max(best, xor_);
        }
        return best;
    }
};
