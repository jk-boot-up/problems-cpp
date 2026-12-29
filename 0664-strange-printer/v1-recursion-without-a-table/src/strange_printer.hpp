#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class StrangePrinter {
public:
    int strangePrinter(const std::string& s) {
        if (s.empty()) return 0;
        int best = 1 + strangePrinter(s.substr(1));
        for (int k = 1; k < std::ssize(s); ++k)
            if (s[k] == s[0]) best = std::min(best, strangePrinter(s.substr(0, k)) + strangePrinter(s.substr(k + 1)));
        return best;
    }
};
