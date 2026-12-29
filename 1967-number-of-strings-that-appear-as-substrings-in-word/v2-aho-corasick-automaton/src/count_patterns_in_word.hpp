#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class CountPatternsInWord {
public:
    int numOfStrings(const std::vector<std::string>& patterns, const std::string& word) {
        std::vector<std::vector<int>> next(1, std::vector<int>(26));  // the trie; node 0 is the root
        std::vector<int> end(patterns.size());
        for (int p = 0; p < std::ssize(patterns); ++p) {
            int node = 0;
            for (char c : patterns[p]) {
                if (next[node][c - 'a'] == 0) {
                    next[node][c - 'a'] = std::ssize(next);
                    next.emplace_back(26);
                }
                node = next[node][c - 'a'];
            }
            end[p] = node;
        }
        std::vector<int> fail(next.size());
        std::vector<int> order = {0};
        for (int i = 0; i < std::ssize(order); ++i) {
            int node = order[i];
            for (int c = 0; c < 26; ++c) {
                int child = next[node][c], shortcut = node == 0 ? 0 : next[fail[node]][c];
                if (child == 0) {
                    next[node][c] = shortcut;
                } else {
                    fail[child] = shortcut;
                    order.push_back(child);
                }
            }
        }
        std::vector<bool> reached(next.size());
        int state = 0;
        for (char c : word) {
            state = next[state][c - 'a'];
            reached[state] = true;
        }
        for (int i = std::ssize(order) - 1; i > 0; --i) {
            if (reached[order[i]]) reached[fail[order[i]]] = true;
        }
        return static_cast<int>(std::count_if(end.begin(), end.end(), [&](int e) { return reached[e]; }));
    }
};
