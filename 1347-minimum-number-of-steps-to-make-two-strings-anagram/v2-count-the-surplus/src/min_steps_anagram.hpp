#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MinStepsAnagram {
public:
    int minSteps(const std::string& s, const std::string& t) {
        std::vector<int> diff(26);
        for (int i = 0; i < std::ssize(s); ++i) {
            ++diff[s[i] - 'a'];
            --diff[t[i] - 'a'];
        }
        int steps = 0;
        for (int d : diff) steps += std::max(0, d);
        return steps;
    }
};
