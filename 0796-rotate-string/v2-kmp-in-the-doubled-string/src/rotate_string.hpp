#pragma once

#include <iterator>
#include <string>
#include <vector>

class RotateString {
public:
    bool rotateString(const std::string& s, const std::string& goal) {
        int n = std::ssize(s);
        if (n != std::ssize(goal)) return false;
        std::vector<int> fail(n);
        for (int i = 1, k = 0; i < n; ++i) {
            while (k > 0 && goal[i] != goal[k]) k = fail[k - 1];
            if (goal[i] == goal[k]) ++k;
            fail[i] = k;
        }
        for (int i = 0, k = 0; i < 2 * n; ++i) {
            char c = s[i % n];
            while (k > 0 && c != goal[k]) k = fail[k - 1];
            if (c == goal[k]) ++k;
            if (k == n) return true;
        }
        return false;
    }
};
