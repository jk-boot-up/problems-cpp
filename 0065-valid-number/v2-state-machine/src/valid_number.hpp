#pragma once

#include <string>
#include <vector>

class ValidNumber {
    inline static const std::vector<std::vector<int>> NEXT = {{1, 2, 3, -1},   {-1, 2, 3, -1}, {-1, 2, 4, 5},
                                                              {-1, 4, -1, -1}, {-1, 4, -1, 5}, {6, 7, -1, -1},
                                                              {-1, 7, -1, -1}, {-1, 7, -1, -1}};

public:
    bool isNumber(const std::string& s) {
        int state = 0;
        for (char c : s) {
            int kind;
            if (c == '+' || c == '-') kind = 0;
            else if (c >= '0' && c <= '9') kind = 1;
            else if (c == '.') kind = 2;
            else if (c == 'e' || c == 'E') kind = 3;
            else return false;
            state = NEXT[state][kind];
            if (state < 0) return false;
        }
        return state == 2 || state == 4 || state == 7;
    }
};
