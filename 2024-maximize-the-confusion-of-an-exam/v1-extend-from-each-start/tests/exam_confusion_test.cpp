#include "../src/exam_confusion.hpp"

#include "check.hpp"

static ExamConfusion solution;

TEST(examples) {
    expectEqual(4, solution.maxConsecutiveAnswers("TTFF", 2));
    expectEqual(3, solution.maxConsecutiveAnswers("TFFT", 1));
    expectEqual(5, solution.maxConsecutiveAnswers("TTFTTFTT", 1));
    expectEqual(1, solution.maxConsecutiveAnswers("F", 1));
}
