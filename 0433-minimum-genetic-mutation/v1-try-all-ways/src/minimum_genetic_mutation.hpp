#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MinimumGeneticMutation {
public:
    int minMutation(const std::string& startGene, const std::string& endGene, const std::vector<std::string>& bank) {
        std::vector<bool> used(bank.size());
        int steps = search(startGene, endGene, bank, used);
        return steps > std::ssize(bank) ? -1 : steps;
    }

private:
    int search(const std::string& gene, const std::string& goal, const std::vector<std::string>& bank,
               std::vector<bool>& used) {
        if (gene == goal) return 0;
        int best = std::ssize(bank) + 1;
        for (int i = 0; i < std::ssize(bank); ++i) {
            if (used[i] || !oneApart(gene, bank[i])) continue;
            used[i] = true;
            best = std::min(best, 1 + search(bank[i], goal, bank, used));
            used[i] = false;
        }
        return best;
    }

    bool oneApart(const std::string& a, const std::string& b) {
        int different = 0;
        for (int i = 0; i < std::ssize(a); ++i)
            if (a[i] != b[i]) ++different;
        return different == 1;
    }
};
