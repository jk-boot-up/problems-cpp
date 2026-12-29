#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class BestTeam {
public:
    int bestTeamScore(const std::vector<int>& scores, const std::vector<int>& ages) {
        int n = std::ssize(scores);
        std::vector<int> sorted = scores, tree(n + 1), order(n);
        std::sort(sorted.begin(), sorted.end());
        std::iota(order.begin(), order.end(), 0);
        std::sort(order.begin(), order.end(),
                  [&](int a, int b) { return ages[a] != ages[b] ? ages[a] < ages[b] : scores[a] < scores[b]; });
        int best = 0;
        for (int p : order) {
            // 1-based position of the last equal score, so equal scores share one rank
            int rank = static_cast<int>(std::upper_bound(sorted.begin(), sorted.end(), scores[p]) - sorted.begin());
            int team = 0;
            for (int i = rank; i > 0; i &= i - 1) team = std::max(team, tree[i]);
            team += scores[p];
            for (int i = rank; i <= n; i += i & -i) tree[i] = std::max(tree[i], team);
            best = std::max(best, team);
        }
        return best;
    }
};
