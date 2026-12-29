#pragma once

#include <iterator>
#include <string>

class RotateString {
public:
    bool rotateString(const std::string& s, const std::string& goal) {
        int n = std::ssize(s);
        if (n != std::ssize(goal)) return false;
        for (int shift = 0; shift < n; ++shift) {
            int i = 0;
            while (i < n && s[(shift + i) % n] == goal[i]) ++i;
            if (i == n) return true;
        }
        return false;
    }
};
