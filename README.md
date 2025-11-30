# My Blind 75

At the time of writing this, I am about to board a 20 hour flight. I wanted to practice DSA on the flight in a Neetcode style enviroment. However, I couldn't find a similar repo that made this possible. So, I made this. This is purely vibecoded (sub 5 prompts, Gemini is so so good)so maybe there's some mistakes.

This repo contains a skeleton to practice the Blind 75 LeetCode questions. The structure is designed for focused practice with automated test runners for every problem.

## Directory Structure

The project is organized by topic, with each question in its own subdirectory:

```
my-blind-75/
├── Topic/                  # e.g., Arrays, DynamicProgramming
│   ├── QuestionName/       # e.g., 1twoSum
│   │   ├── readme.md       # Problem description
│   │   └── solution.py     # Solution implementation + Test suite
```

## How to Use

Each `solution.py` file is self-contained. It includes:
1.  The `Solution` class with the method signature.
2.  A `__name__ == '__main__'` block that runs a custom test suite.

### Running Tests

To test a solution, simply run the python file:

```bash
python3 path/to/question/solution.py
```

**Output Format:**

```
Test 1: input = ... : ✅
Test 2: input = ... : ❌
Got:
...
Expected:
...
==========================
Passed X/Y tests
```

## Progress

- [ ] Arrays
- [ ] Binary
- [ ] Dynamic Programming
- [ ] Graph
- [ ] Intervals
- [ ] Linked List
- [ ] Matrix
- [ ] String
- [ ] Trees

I copied the project structure and question markdowns from https://github.com/Sugapriyan-P-K/blind75