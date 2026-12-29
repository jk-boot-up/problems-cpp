#pragma once

#include <iterator>
#include <string>
#include <vector>

class RepeatedStringMatch {
public:
    int repeatedStringMatch(const std::string& a, const std::string& b) {
        int n = std::ssize(a), m = std::ssize(b);
        std::vector<int> border(m);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && b[i] != b[k]) k = border[k - 1];
            if (b[i] == b[k]) ++k;
            border[i] = k;
        }
        for (int i = 0, k = 0; i - k < n; ++i) {
            char c = a[i % n];
            while (k > 0 && c != b[k]) k = border[k - 1];
            if (c == b[k]) ++k;
            if (k == m) return i / n + 1;
        }
        return -1;
    }
};
