#pragma once

#include <functional>
#include <iterator>
#include <numeric>
#include <queue>
#include <string>
#include <vector>

class SmallestStringWithSwaps {
    using MinHeap = std::priority_queue<char, std::vector<char>, std::greater<>>;

public:
    std::string smallestStringWithSwaps(const std::string& s, const std::vector<std::vector<int>>& pairs) {
        int n = std::ssize(s);
        std::vector<int> parent(n);
        std::iota(parent.begin(), parent.end(), 0);
        for (const std::vector<int>& p : pairs) parent[find(parent, p[0])] = find(parent, p[1]);
        std::vector<MinHeap> letters(n);
        for (int i = 0; i < n; ++i) letters[find(parent, i)].push(s[i]);
        std::string out;
        for (int i = 0; i < n; ++i) {
            MinHeap& heap = letters[find(parent, i)];
            out += heap.top();
            heap.pop();
        }
        return out;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
