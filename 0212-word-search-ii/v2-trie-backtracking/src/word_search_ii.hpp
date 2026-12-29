#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordSearchII {
    struct Node {
        std::vector<Node*> children = std::vector<Node*>(26);
        std::string word;  // empty unless a word ends here
    };

public:
    std::vector<std::string> findWords(std::vector<std::string> board, const std::vector<std::string>& words) {
        Node* root = new Node();
        for (const std::string& w : words) {
            Node* n = root;
            for (char c : w) {
                if (n->children[c - 'a'] == nullptr) n->children[c - 'a'] = new Node();
                n = n->children[c - 'a'];
            }
            n->word = w;
        }
        std::vector<std::string> found;
        for (int r = 0; r < std::ssize(board); ++r) {
            for (int c = 0; c < std::ssize(board[0]); ++c) dfs(board, r, c, root, found);
        }
        return found;
    }

private:
    void dfs(std::vector<std::string>& board, int r, int c, Node* parent, std::vector<std::string>& found) {
        if (r < 0 || c < 0 || r >= std::ssize(board) || c >= std::ssize(board[0])) return;
        char ch = board[r][c];
        if (ch == '#' || parent->children[ch - 'a'] == nullptr) return;
        Node* node = parent->children[ch - 'a'];
        if (!node->word.empty()) {
            found.push_back(node->word);
            node->word.clear();
        }
        board[r][c] = '#';
        dfs(board, r + 1, c, node, found);
        dfs(board, r - 1, c, node, found);
        dfs(board, r, c + 1, node, found);
        dfs(board, r, c - 1, node, found);
        board[r][c] = ch;
    }
};
