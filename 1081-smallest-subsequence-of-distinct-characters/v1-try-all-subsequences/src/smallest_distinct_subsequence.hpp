#pragma once

#include <iterator>
#include <set>
#include <string>

class SmallestDistinctSubsequence {
    std::string best;

public:
    std::string smallestSubsequence(const std::string& s) {
        best.clear();
        std::set<char> letters(s.begin(), s.end());
        choose(s, 0, "", std::ssize(letters));
        return best;
    }

private:
    void choose(const std::string& s, int i, const std::string& taken, int need) {
        if (std::ssize(taken) == need) {
            if (best.empty() || taken < best) best = taken;
            return;
        }
        if (i == std::ssize(s)) return;
        if (taken.find(s[i]) == std::string::npos) choose(s, i + 1, taken + s[i], need);
        choose(s, i + 1, taken, need);
    }
};
