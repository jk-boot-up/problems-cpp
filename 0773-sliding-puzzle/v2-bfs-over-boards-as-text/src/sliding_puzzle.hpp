#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class SlidingPuzzle {
public:
    int slidingPuzzle(const std::vector<std::vector<int>>& board) {
        std::vector<std::vector<int>> next = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};
        std::string text;
        for (const std::vector<int>& row : board)
            for (int x : row) text += std::to_string(x);
        std::string start = text;
        MyHashSet<std::string> seen;
        seen.insert(start);
        std::queue<std::string> queue;
        queue.push(start);
        for (int moves = 0; !queue.empty(); ++moves) {
            for (int left = std::ssize(queue); left > 0; --left) {
                std::string s = std::move(queue.front());
                queue.pop();
                if (s == "123450") return moves;
                int zero = static_cast<int>(s.find('0'));
                for (int to : next[zero]) {
                    std::string a = s;
                    a[zero] = a[to];
                    a[to] = '0';
                    std::string t = a;
                    if (seen.contains(t)) continue;
                    seen.insert(t);
                    queue.push(std::move(t));
                }
            }
        }
        return -1;
    }
};
