#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MinDeletionsBalanced {
public:
    int minimumDeletions(const std::string& s) {
        int n = std::ssize(s), before = 0;
        std::vector<int> after(n + 1);
        for (int i = n - 1; i >= 0; --i) after[i] = after[i + 1] + (s[i] == 'a' ? 1 : 0);
        int best = after[0];
        for (int k = 1; k <= n; ++k) {
            if (s[k - 1] == 'b') ++before;
            best = std::min(best, before + after[k]);
        }
        return best;
    }
};
