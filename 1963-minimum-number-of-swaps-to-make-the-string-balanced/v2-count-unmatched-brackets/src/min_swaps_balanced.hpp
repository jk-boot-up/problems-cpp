#pragma once

#include <iterator>
#include <string>

class MinSwapsBalanced {
public:
    int minSwaps(const std::string& s) {
        int open = 0, unmatched = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == '[') ++open;
            else if (open > 0) --open;
            else ++unmatched;
        }
        return (unmatched + 1) / 2;
    }
};
