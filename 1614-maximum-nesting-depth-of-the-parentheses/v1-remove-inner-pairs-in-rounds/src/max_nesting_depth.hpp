#pragma once

#include <string>

#include "string_utils.hpp"

class MaxNestingDepth {
public:
    int maxDepth(std::string s) {
        std::erase_if(s, [](char c) { return c != '(' && c != ')'; });
        int rounds = 0;
        while (!s.empty()) {
            s = replaceAll(s, "()", "");  // removes every innermost pair at once
            ++rounds;
        }
        return rounds;
    }
};
