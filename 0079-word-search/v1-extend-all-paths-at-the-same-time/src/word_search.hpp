#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

class WordSearch {
    struct Path {
        int cell;
        long long visited;
    };

public:
    bool exist(const std::vector<std::string>& board, const std::string& word) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<Path> paths;
        for (int i = 0; i < m * n; ++i)
            if (board[i / n][i % n] == word[0]) paths.push_back(Path{i, 1LL << i});
        for (int k = 1; k < std::ssize(word); ++k) {
            std::vector<Path> longer;
            for (const Path& p : paths) {
                for (int d = 0; d < 4; ++d) {
                    int r = p.cell / n + (d - 1) % 2, c = p.cell % n + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || board[r][c] != word[k]) continue;
                    long long bit = 1LL << (r * n + c);
                    if ((p.visited & bit) == 0) longer.push_back(Path{r * n + c, p.visited | bit});
                }
            }
            paths = std::move(longer);
        }
        return !paths.empty();
    }
};
