# Problem D: Visible Trees

There are trees that varies in height, ordered in a straight line, when a "A" walked past each trees, he recorded the height of the tree in order. When he looked back he will only see a portion of the trees that are visible to him in the line because trees has different heights that covers each other, any trees that is shorter than the one in front will not be visible and vice versa. Find how many trees can "A" see when he looked back after he walked past each trees.

## Input

- First line will be a positive integer **N** (1 <= N <= 10) of cases.
- Second line will have **T** (1 <= T <= 80) as the first number in the line that tells how many trees there are in the line and trees will be separated by space and in order.

## Output

Each cases will show "Case X: " when X is the case number (starting from 1) and follows with the number of trees that "A" can see when he looked back.

## Example

| Sample Input                         | Sample Output |
| ------------------------------------ | ------------- |
| 3                                    | Case 1: 1     |
| 12 1 2 3 4 5 6 7 8 9 10 11 12        | Case 2: 3     |
| 8 2 13 6 1 7 2 1 3                   | Case 3: 4     |
| 5 15 10 10 9 8                       |               |
