#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class TopKFrequentWords {
public:
    std::vector<std::string> topKFrequent(const std::vector<std::string>& words, int k) {
        MyHashMap<std::string, int> count;
        for (const std::string& w : words) ++count[w];
        // the worst word is on top: lowest count, and last in the alphabet among equals
        auto better = [&](const std::string& a, const std::string& b) {
            int ca = count.at(a), cb = count.at(b);
            return ca != cb ? ca > cb : a < b;
        };
        std::priority_queue<std::string, std::vector<std::string>, decltype(better)> heap(better);
        for (const std::string& w : count.keys()) {
            heap.push(w);
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<std::string> out;
        for (; !heap.empty(); heap.pop()) out.push_back(heap.top());
        std::reverse(out.begin(), out.end());
        return out;
    }
};
