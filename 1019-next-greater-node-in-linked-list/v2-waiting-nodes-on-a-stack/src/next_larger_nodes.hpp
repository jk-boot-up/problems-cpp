#pragma once

#include <iterator>
#include <stack>
#include <vector>

#include "list_node.hpp"

class NextLargerNodes {
public:
    std::vector<int> nextLargerNodes(ListNode* head) {
        std::vector<int> values;
        for (ListNode* n = head; n != nullptr; n = n->next) values.push_back(n->val);
        std::vector<int> answer(values.size());
        std::stack<int> waiting;
        for (int i = 0; i < std::ssize(answer); ++i) {
            while (!waiting.empty() && values[waiting.top()] < values[i]) {
                answer[waiting.top()] = values[i];
                waiting.pop();
            }
            waiting.push(i);
        }
        return answer;
    }
};
