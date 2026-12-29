#pragma once

#include <iterator>
#include <string>

class ShortestBeautifulSubstring {
public:
    std::string shortestBeautifulSubstring(const std::string& s, int k) {
        std::string best = "";
        for (int l = 0, r = 0, ones = 0; r < std::ssize(s); ++r) {
            ones += s[r] - '0';
            while (ones > k || (l < r && s[l] == '0')) ones -= s[l++] - '0';
            if (ones < k) continue;
            std::string t = s.substr(l, r + 1 - l);
            if (best.empty() || std::ssize(t) < std::ssize(best) ||
                (std::ssize(t) == std::ssize(best) && t.compare(best) < 0))
                best = t;
        }
        return best;
    }
};
