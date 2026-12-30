#include "../src/populating_next_right.hpp"

#include <string>
#include <vector>

#include "../src/string_utils.hpp"
#include "check.hpp"

static PopulatingNextRight solution;

static std::vector<std::string> levels(PopulatingNextRight::Node* root) {
    std::vector<std::string> out;
    for (PopulatingNextRight::Node* start = root; start != nullptr;) {
        std::string sb;
        PopulatingNextRight::Node* nextStart = nullptr;
        for (PopulatingNextRight::Node* n = start; n != nullptr; n = n->next) {
            sb += std::to_string(n->val);
            sb += ' ';
            if (nextStart == nullptr) nextStart = n->left != nullptr ? n->left : n->right;
        }
        out.push_back(trim(sb));
        PopulatingNextRight::Node* probe = start;
        while (nextStart == nullptr && probe != nullptr) {
            nextStart = probe->left != nullptr ? probe->left : probe->right;
            probe = probe->next;
        }
        start = nextStart;
    }
    return out;
}

TEST(example) {
    PopulatingNextRight::Node* n4 = new PopulatingNextRight::Node(4);
    PopulatingNextRight::Node* n5 = new PopulatingNextRight::Node(5);
    PopulatingNextRight::Node* n7 = new PopulatingNextRight::Node(7);
    PopulatingNextRight::Node* root = new PopulatingNextRight::Node(1, new PopulatingNextRight::Node(2, n4, n5),
                                                                    new PopulatingNextRight::Node(3, nullptr, n7));
    solution.connect(root);
    expectEqual({"1", "2 3", "4 5 7"}, levels(root));
    expectTrue(n7->next == nullptr);
    for (PopulatingNextRight::Node* n : {n4, n5, n7, root->left, root->right, root}) delete n;
}

TEST(empty) { expectTrue(solution.connect(nullptr) == nullptr); }
