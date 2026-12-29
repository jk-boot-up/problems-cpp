#pragma once

#include <string>

class MinAddParentheses {
public:
    int minAddToMakeValid(const std::string& s) {
        int open = 0, added = 0;
        for (char c : s) {
            if (c == '(') ++open;
            else if (open > 0) --open;
            else ++added;
        }
        return added + open;
    }
};
