#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SubstringBeauty {
public:
    int beautySum(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            std::vector<int> count(26);
            for (int j = i; j < std::ssize(s); ++j) {
                ++count[s[j] - 'a'];
                int most = 0, least = std::ssize(s);
                for (int c : count) {
                    most = std::max(most, c);
                    if (c > 0) least = std::min(least, c);
                }
                total += most - least;
            }
        }
        return total;
    }
};
