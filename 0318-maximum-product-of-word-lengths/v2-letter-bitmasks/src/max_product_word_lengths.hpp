#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaxProductWordLengths {
public:
    int maxProduct(const std::vector<std::string>& words) {
        int n = std::ssize(words);
        std::vector<int> mask(n);
        for (int i = 0; i < n; ++i)
            for (char c : words[i]) mask[i] |= 1 << (c - 'a');
        int best = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if ((mask[i] & mask[j]) == 0)
                    best = std::max(best, static_cast<int>(words[i].size()) * static_cast<int>(words[j].size()));
        return best;
    }
};
