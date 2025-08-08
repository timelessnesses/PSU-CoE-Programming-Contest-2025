# Problem E: Buy-2-Get-1-Free

Centram mall has a special promotion named ***Buy-2-Get-1-Free*** that applies for pay for 2 items and get 1 for free for one receipt. (Receipt that has less than 3 items will not be eligible for the promotion and needs to pay in full price.) The product that got discounted will always be the lowest priced product in the receipt. Write a program that calculates the amount of money that needs to be paid for the receipt as **LOW** as possible.

Example being if we have products with prices of **50, 120, 80, 250, 200, 100, 55** for these products we can pay at minimum **680 baht** from paying each items in groups of 3 as the first receipt (120, 250, 200) will get a discount of 120 baht, the second receipt (80, 100, 55) will get a discount of 55 baht and the last receipt (50) will need to be paid in full price. So the total amount of money that needs to be paid is **680 baht**. (We got the discount of 120 + 55 = 175 baht)

## Input

- First line will be a positive integer **N** (1 <= N <= 10) of cases.
- N lines will be the test cases, in each test case there will be first number to be a count of products which is a positive integer and will never exceeds 19 items and follows with the product prices that are separated by space that will be a positive integer that will never exceeds 20,000 baht.

## Output

Each cases will show "Case X: " when X is the case number (starting from 1) and follows with the amount of money that needs to be paid for the receipt as **LOW** as possible.

## Example

| Sample Input                            | Sample Output  |
| --------------------------------------- | -------------- |
| 5                                       | Case 1: 680    |
| 7 50 120 80 250 200 100 55              | Case 2: 950    |
| 2 150 800                               | Case 3: 800    |
| 3 100 500 300                           | Case 4: 18508  |
| 8 2080 3100 1905 4807 135 680 1000 8901 | Case 5: 275    |
| 6 90 45 60 80 60 130                    |                |
