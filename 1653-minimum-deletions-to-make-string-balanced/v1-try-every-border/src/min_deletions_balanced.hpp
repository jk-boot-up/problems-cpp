#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MinDeletionsBalanced {
public:
    int minimumDeletions(const std::string& s) {
        int best = std::ssize(s);
        for (int k = 0; k <= std::ssize(s); ++k) {
            int wrong = 0;
            for (int i = 0; i < std::ssize(s); ++i)
                if (s[i] == (i < k ? 'b' : 'a')) ++wrong;
            best = std::min(best, wrong);
        }
        return best;
    }
};
