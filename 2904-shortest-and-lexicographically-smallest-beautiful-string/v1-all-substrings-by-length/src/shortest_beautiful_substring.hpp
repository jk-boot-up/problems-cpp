#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class ShortestBeautifulSubstring {
public:
    std::string shortestBeautifulSubstring(const std::string& s, int k) {
        for (int length = k; length <= std::ssize(s); ++length) {
            std::string best;
            for (int i = 0; i + length <= std::ssize(s); ++i) {
                std::string t = s.substr(i, length);
                if (std::count(t.begin(), t.end(), '1') == k && (best.empty() || t < best)) best = t;
            }
            if (!best.empty()) return best;
        }
        return "";
    }
};
