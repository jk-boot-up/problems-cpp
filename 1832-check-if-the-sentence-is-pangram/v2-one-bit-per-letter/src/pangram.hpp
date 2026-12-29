#pragma once

#include <string>

class Pangram {
public:
    bool checkIfPangram(const std::string& sentence) {
        int seen = 0;
        for (char c : sentence) seen |= 1 << (c - 'a');
        return seen == (1 << 26) - 1;
    }
};
