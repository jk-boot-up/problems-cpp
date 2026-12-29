#pragma once

#include <algorithm>
#include <iterator>
#include <string>

#include "my_hash_map.hpp"

class ZumaGame {
    MyHashMap<std::string, int> memo;

public:
    int findMinStep(const std::string& board, const std::string& hand) {
        std::string h = hand;
        std::sort(h.begin(), h.end());
        int best = solve(board, h);
        return best > std::ssize(hand) ? -1 : best;
    }

private:
    int solve(const std::string& board, const std::string& hand) {
        if (board.empty()) return 0;
        if (hand.empty()) return 100;
        std::string key = board + " " + hand;
        if (memo.contains(key)) return memo.at(key);
        int best = 100;
        for (int k = 0; k < std::ssize(hand); ++k) {
            if (k > 0 && hand[k] == hand[k - 1]) continue;
            std::string rest = hand.substr(0, k) + hand.substr(k + 1);
            for (int i = 0; i <= std::ssize(board); ++i)
                best = std::min(best, 1 + solve(collapse(board.substr(0, i) + hand[k] + board.substr(i)), rest));
        }
        memo[key] = best;
        return best;
    }

    std::string collapse(const std::string& s) {
        for (int i = 0, j; i < std::ssize(s); i = j) {
            for (j = i; j < std::ssize(s) && s[j] == s[i];) ++j;
            if (j - i >= 3) return collapse(s.substr(0, i) + s.substr(j));
        }
        return s;
    }
};
