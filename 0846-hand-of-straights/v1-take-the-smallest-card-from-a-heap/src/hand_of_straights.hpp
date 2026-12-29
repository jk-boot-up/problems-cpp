#pragma once

#include <algorithm>
#include <functional>
#include <vector>

class HandOfStraights {
public:
    bool isNStraightHand(const std::vector<int>& hand, int groupSize) {
        if (hand.size() % groupSize != 0) return false;
        std::vector<int> cards = hand;
        std::make_heap(cards.begin(), cards.end(), std::greater<>());
        while (!cards.empty()) {
            std::pop_heap(cards.begin(), cards.end(), std::greater<>());
            int first = cards.back();
            cards.pop_back();
            for (int i = 1; i < groupSize; ++i)
                if (!remove(cards, first + i)) return false;
        }
        return true;
    }

private:
    bool remove(std::vector<int>& heap, int card) {
        auto place = std::find(heap.begin(), heap.end(), card);
        if (place == heap.end()) return false;
        *place = heap.back();
        heap.pop_back();
        std::make_heap(heap.begin(), heap.end(), std::greater<>());
        return true;
    }
};
