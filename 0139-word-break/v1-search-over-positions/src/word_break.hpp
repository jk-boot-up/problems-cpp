#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <vector>

class WordBreak {
public:
    bool wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        std::vector<bool> seen(s.size() + 1);
        std::queue<int> queue;
        queue.push(0);
        while (!queue.empty()) {
            int from = queue.front();
            queue.pop();
            for (const std::string& word : wordDict) {
                int to = from + std::ssize(word);
                if (!(s.compare(from, word.size(), word) == 0) || seen[to]) continue;
                if (to == std::ssize(s)) return true;
                seen[to] = true;
                queue.push(to);
            }
        }
        return false;
    }
};
