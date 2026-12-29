#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class DominantOnes {
public:
    int numberOfSubstrings(const std::string& s) {
        int n = std::ssize(s), total = 0;
        std::vector<int> before(n + 1);  // places from 1 on: the last zero before this place, or 0
        for (int i = 1; i <= n; ++i) before[i] = i == 1 || s[i - 2] == '0' ? i - 1 : before[i - 1];
        for (int end = 1; end <= n; ++end) {
            int zeros = s[end - 1] == '0' ? 1 : 0;
            for (int start = end; start > 0 && zeros * zeros <= n; start = before[start], ++zeros) {
                int ones = end - before[start] - zeros;
                if (ones >= zeros * zeros) total += std::min(start - before[start], ones - zeros * zeros + 1);
            }
        }
        return total;
    }
};
