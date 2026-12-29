#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SubstringBeauty {
public:
    int beautySum(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i)
            for (int j = i; j < std::ssize(s); ++j) total += beauty(s, i, j);
        return total;
    }

private:
    int beauty(const std::string& s, int from, int to) {
        std::vector<int> count(26);
        for (int i = from; i <= to; ++i) ++count[s[i] - 'a'];
        int most = 0, least = std::ssize(s);
        for (int c : count) {
            most = std::max(most, c);
            if (c > 0) least = std::min(least, c);
        }
        return most - least;
    }
};
