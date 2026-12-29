#pragma once

#include <algorithm>
#include <deque>
#include <iterator>
#include <vector>

class RevealCardsIncreasing {
public:
    std::vector<int> deckRevealedIncreasing(std::vector<int> deck) {
        std::sort(deck.begin(), deck.end());
        std::deque<int> cards;
        for (int i = std::ssize(deck) - 1; i >= 0; --i) {
            if (!cards.empty()) {
                const int back = cards.back();
                cards.pop_back();
                cards.push_front(back);
            }
            cards.push_front(deck[i]);
        }
        std::vector<int> out(deck.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            out[i] = cards.front();
            cards.pop_front();
        }
        return out;
    }
};
