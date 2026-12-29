#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class ZumaGame {
public:
    int findMinStep(const std::string& board, const std::string& hand) {
        std::string h = hand;
        std::sort(h.begin(), h.end());
        MyHashSet<std::string> seen;
        std::queue<std::vector<std::string>> queue;
        queue.push({board, h});
        for (int steps = 1; !queue.empty(); ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                std::vector<std::string> state = std::move(queue.front());
                queue.pop();
                const std::string& b = state[0];
                const std::string& balls = state[1];
                for (int k = 0; k < std::ssize(balls); ++k) {
                    char c = balls[k];
                    if (k > 0 && balls[k - 1] == c) continue;
                    std::string rest = balls.substr(0, k) + balls.substr(k + 1);
                    for (int i = 0; i < std::ssize(b); ++i) {
                        if (i > 0 && b[i - 1] == c) continue;  // same as inserting before this group
                        bool joins = b[i] == c, separates = i > 0 && b[i - 1] == b[i];
                        if (!joins && !separates) continue;
                        std::string next = collapse(b.substr(0, i) + c + b.substr(i));
                        if (next.empty()) return steps;
                        if (!rest.empty() && seen.insert(next + " " + rest)) queue.push({next, rest});
                    }
                }
            }
        }
        return -1;
    }

private:
    std::string collapse(const std::string& s) {
        for (int i = 0, j; i < std::ssize(s); i = j) {
            for (j = i; j < std::ssize(s) && s[j] == s[i];) ++j;
            if (j - i >= 3) return collapse(s.substr(0, i) + s.substr(j));
        }
        return s;
    }
};
