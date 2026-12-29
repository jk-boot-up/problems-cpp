#pragma once

#include <algorithm>
#include <string>
#include <vector>

class MaximumBalloons {
public:
    int maxNumberOfBalloons(const std::string& text) {
        std::vector<int> c(26);
        for (char ch : text) ++c[ch - 'a'];
        return std::min(std::min(c['b' - 'a'], c['a' - 'a']),
                        std::min(std::min(c['l' - 'a'] / 2, c['o' - 'a'] / 2), c['n' - 'a']));
    }
};
