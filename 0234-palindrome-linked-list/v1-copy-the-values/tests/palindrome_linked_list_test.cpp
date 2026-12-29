#include "../src/palindrome_linked_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static PalindromeLinkedList solution;

TEST(examples) {
    expectTrue(solution.isPalindrome(ListNode::of({1, 2, 2, 1})));
    expectFalse(solution.isPalindrome(ListNode::of({1, 2})));
    expectTrue(solution.isPalindrome(ListNode::of({1, 2, 3, 2, 1})));
}
