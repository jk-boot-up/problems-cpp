#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class OpenTheLock {
public:
    int openLock(const std::vector<std::string>& deadends, const std::string& target) {
        MyHashSet<std::string> blocked;
        for (const std::string& d : deadends) blocked.insert(d);
        if (blocked.contains("0000")) return -1;
        MyHashSet<std::string> seen;
        std::queue<std::string> queue;
        queue.push("0000");
        seen.insert("0000");
        for (int moves = 0; !queue.empty(); ++moves) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::string cur = std::move(queue.front());
                queue.pop();
                if (cur == target) return moves;
                std::string c = cur;
                for (int w = 0; w < 4; ++w) {
                    char orig = c[w];
                    for (int delta : std::vector<int>{1, 9}) {
                        c[w] = static_cast<char>('0' + (orig - '0' + delta) % 10);
                        std::string next = c;
                        if (!blocked.contains(next) && seen.insert(next)) queue.push(next);
                    }
                    c[w] = orig;
                }
            }
        }
        return -1;
    }
};
