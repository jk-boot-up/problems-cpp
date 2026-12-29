#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class MinimumGeneticMutation {
public:
    int minMutation(const std::string& startGene, const std::string& endGene, const std::vector<std::string>& bank) {
        MyHashSet<std::string> valid;
        for (const std::string& g : bank) valid.insert(g);
        if (!valid.contains(endGene)) return -1;
        MyHashSet<std::string> seen;
        seen.insert(startGene);
        std::queue<std::string> queue;
        queue.push(startGene);
        for (int steps = 0; !queue.empty(); ++steps) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::string g = std::move(queue.front());
                queue.pop();
                if (g == endGene) return steps;
                std::string chars = g;
                for (int i = 0; i < std::ssize(chars); ++i) {
                    char original = chars[i];
                    for (char c : std::string("ACGT")) {
                        chars[i] = c;
                        std::string next = chars;
                        if (valid.contains(next) && seen.insert(next)) queue.push(next);
                    }
                    chars[i] = original;
                }
            }
        }
        return -1;
    }
};
