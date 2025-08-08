# Problem B: Mean Square

From N amount of data that is between -1,000 and 1000, find the mean square of the data that can be calculated by averaging the sum of elements being powered to 2 as shown in the formula below.

$$
    \[
        data: \quad x_1, x_2, x_3, \dotsc, x_n
    \]
    \[
        MS = \frac{\sum_{i=1}^n (x_i^2)}{n}
    \]
$$

## Input

- First line will be a positive integer **N** (5 <= N <= 1,000) for the amount of data.
- Next line will be the data that is **N** amount separated by space. Can be multiple lines or empty lines as well. And the data will be an integer, meaning it can be negative or positive.

## Output

Output the mean square of the data that can be calculated by averaging the sum of elements being powered to 2 as shown in the formula above. The output should be displayed as **2 points floating point number**.

## Example

| Sample Input                         | Sample Output |
| ------------------------------------ | ------------- |
| 10                                   | 44.50         |
| 4 -12 -5 8 0                         |               |
| 7 3 5                                |               |
| 8 7                                  |               |
