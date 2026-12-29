#pragma once

#include <optional>
#include <vector>

class StoneGameNine {
    std::vector<std::vector<std::vector<std::optional<bool>>>> memo;

public:
    bool stoneGameIX(const std::vector<int>& stones) {
        std::vector<int> left(3);
        for (int s : stones) ++left[s % 3];
        memo = std::vector<std::vector<std::vector<std::optional<bool>>>>(
            left[0] + 1,
            std::vector<std::vector<std::optional<bool>>>(left[1] + 1, std::vector<std::optional<bool>>(left[2] + 1)));
        return aliceWins(left, 0, true);
    }

private:
    bool aliceWins(std::vector<int>& left, int sum, bool aliceMoves) {
        if (left[0] + left[1] + left[2] == 0) return false;
        std::optional<bool> known = memo[left[0]][left[1]][left[2]];
        if (known.has_value()) return *known;
        bool winner = !aliceMoves;  // without a good move, the other player wins
        for (int kind = 0; kind < 3; ++kind) {
            if (left[kind] == 0 || (sum + kind) % 3 == 0) continue;
            --left[kind];
            if (aliceWins(left, (sum + kind) % 3, !aliceMoves) == aliceMoves) winner = aliceMoves;
            ++left[kind];
        }
        memo[left[0]][left[1]][left[2]] = winner;
        return winner;
    }
};
