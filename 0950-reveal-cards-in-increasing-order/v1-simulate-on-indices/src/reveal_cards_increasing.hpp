#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class RevealCardsIncreasing {
public:
    std::vector<int> deckRevealedIncreasing(const std::vector<int>& deck) {
        int n = std::ssize(deck);
        std::vector<int> sorted = deck;
        std::vector<int> out(n);
        std::sort(sorted.begin(), sorted.end());
        std::queue<int> queue;
        for (int i = 0; i < n; ++i) queue.push(i);
        for (int card : sorted) {
            out[queue.front()] = card;
            queue.pop();
            if (!queue.empty()) {
                const int front = queue.front();
                queue.pop();
                queue.push(front);
            }
        }
        return out;
    }
};
