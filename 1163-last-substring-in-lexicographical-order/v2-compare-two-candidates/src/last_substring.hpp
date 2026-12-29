#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class LastSubstring {
public:
    std::string lastSubstring(const std::string& s) {
        int best = 0, next = 1, same = 0;
        while (next + same < std::ssize(s)) {
            char a = s[best + same], b = s[next + same];
            if (a == b) {
                ++same;
                continue;
            }
            if (a > b) next += same + 1;
            else {
                best = std::max(best + same + 1, next);
                next = best + 1;
            }
            same = 0;
        }
        return s.substr(best);
    }
};
