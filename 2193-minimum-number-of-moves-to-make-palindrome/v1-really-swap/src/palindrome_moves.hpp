#pragma once

#include <iterator>
#include <string>

class PalindromeMoves {
public:
    int minMovesToMakePalindrome(const std::string& s) {
        std::string t = s;
        int moves = 0;
        while (t.size() > 1) {
            int last = std::ssize(t) - 1, partner = static_cast<int>(t.rfind(t[0]));
            if (partner == 0) {
                moves += last / 2;
            } else {
                moves += last - partner;
                t.erase(partner, 1);
            }
            t.erase(0, 1);
        }
        return moves;
    }
};
