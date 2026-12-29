#pragma once

#include <deque>
#include <iterator>
#include <string>
#include <vector>

class PalindromeMoves {
public:
    int minMovesToMakePalindrome(const std::string& s) {
        int n = std::ssize(s), place = 0;
        std::vector<std::deque<int>> at;
        for (int c = 0; c < 26; ++c) at.emplace_back();
        for (int i = 0; i < n; ++i) at[s[i] - 'a'].push_back(i);
        std::vector<int> target(n, -1);
        for (int i = 0; i < n; ++i) {
            if (target[i] >= 0) continue;
            std::deque<int>& same = at[s[i] - 'a'];
            same.pop_front();
            if (same.empty()) target[i] = n / 2;
            else {
                target[i] = place;
                target[same.back()] = n - 1 - place++;
                same.pop_back();
            }
        }
        std::vector<int> tree(n + 1);
        int moves = 0;
        for (int i = 0; i < n; ++i) {
            moves += i;  // all earlier ones, minus those with a smaller target
            for (int k = target[i] + 1; k > 0; k &= k - 1) moves -= tree[k];
            for (int k = target[i] + 1; k <= n; k += k & -k) ++tree[k];
        }
        return moves;
    }
};
