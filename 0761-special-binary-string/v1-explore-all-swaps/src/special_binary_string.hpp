#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>

#include "my_hash_set.hpp"

class SpecialBinaryString {
public:
    std::string makeLargestSpecial(const std::string& s) {
        MyHashSet<std::string> seen;
        std::queue<std::string> todo;
        todo.push(s);
        seen.insert(s);
        std::string best = s;
        while (!todo.empty()) {
            std::string t = std::move(todo.front());
            todo.pop();
            if (t.compare(best) > 0) best = t;
            for (int i = 0; i < std::ssize(t); ++i) {
                for (int j = i + 2; j < std::ssize(t); j += 2) {
                    if (!special(t, i, j)) continue;
                    for (int k = j + 2; k <= std::ssize(t); k += 2) {
                        if (!special(t, j, k)) continue;
                        std::string next = t.substr(0, i) + t.substr(j, k - j) + t.substr(i, j - i) + t.substr(k);
                        if (seen.insert(next)) todo.push(next);
                    }
                }
            }
        }
        return best;
    }

private:
    bool special(const std::string& t, int from, int to) {
        int open = 0;
        for (int i = from; i < to; ++i) {
            open += t[i] == '1' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
};
