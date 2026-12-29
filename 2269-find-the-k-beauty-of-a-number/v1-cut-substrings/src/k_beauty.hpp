#pragma once

#include <iterator>
#include <string>

class KBeauty {
public:
    int divisorSubstrings(int num, int k) {
        std::string s = std::to_string(num);
        int beauty = 0;
        for (int i = 0; i + k <= std::ssize(s); ++i) {
            long long part = std::stoll(s.substr(i, k));
            if (part != 0 && num % part == 0) ++beauty;
        }
        return beauty;
    }
};
