#pragma once

#include <iterator>
#include <string>

class BuddyStrings {
public:
    bool buddyStrings(const std::string& s, const std::string& goal) {
        if (std::ssize(s) != std::ssize(goal)) return false;
        int first = -1, different = 0, seen = 0;
        bool twice = false;
        for (int i = 0; i < std::ssize(s); ++i) {
            int bit = 1 << (s[i] - 'a');
            twice |= (seen & bit) != 0;
            seen |= bit;
            if (s[i] == goal[i]) continue;
            if (++different == 1) first = i;
            else if (different > 2 || s[i] != goal[first] || s[first] != goal[i]) return false;
        }
        return different == 2 || (different == 0 && twice);
    }
};
