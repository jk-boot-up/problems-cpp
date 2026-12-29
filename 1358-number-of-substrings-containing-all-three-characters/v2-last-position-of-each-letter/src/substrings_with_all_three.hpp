#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SubstringsWithAllThree {
public:
    int numberOfSubstrings(const std::string& s) {
        std::vector<int> last = {-1, -1, -1};
        int count = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            last[s[i] - 'a'] = i;
            count += 1 + std::min(last[0], std::min(last[1], last[2]));
        }
        return count;
    }
};
