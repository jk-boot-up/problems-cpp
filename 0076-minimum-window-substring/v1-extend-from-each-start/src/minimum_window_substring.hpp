#pragma once

#include <iterator>
#include <string>
#include <vector>

class MinimumWindowSubstring {
public:
    std::string minWindow(const std::string& s, const std::string& t) {
        std::string best = "";
        for (int start = 0; start < std::ssize(s); ++start) {
            std::vector<int> need(128);
            for (char c : t) ++need[c];
            int missing = std::ssize(t);
            for (int end = start; end < std::ssize(s); ++end) {
                if (need[s[end]]-- > 0) --missing;
                if (missing > 0) continue;
                if (best.empty() || end - start + 1 < std::ssize(best)) best = s.substr(start, end + 1 - start);
                break;
            }
        }
        return best;
    }
};
