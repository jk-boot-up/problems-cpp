#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class PushDominoes {
public:
    std::string pushDominoes(const std::string& dominoes) {
        std::string d = dominoes;
        int n = std::ssize(d);
        for (int left = -1, i = 0; i <= n; ++i) {
            if (i < n && d[i] == '.') continue;
            char a = left < 0 ? 'L' : d[left], b = i == n ? 'R' : d[i];
            if (a == b) std::fill(d.begin() + left + 1, d.begin() + i, a);
            else if (a == 'R') {
                for (int l = left + 1, r = i - 1; l < r; ++l, --r) {
                    d[l] = 'R';
                    d[r] = 'L';
                }
            }
            left = i;
        }
        return d;
    }
};
