# Problem G: Max Distance
From a group of points in 3D space (x, y ,z), find the maximum distance between any two points. A formula to calculate the distance between two points is given below.

$$
    \[
        distance = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2}
    \]
$$

## Input

Each lines will be a 3 numbers which is a coordinate of a point in 3D space that is separated by space which they are all positive integers that will never exceeds 1,000. There will be maximum of 20 points and final point to be treated as end of input is **0 0 0**. (Don't use this point in the calculation)

## Output

Output the maximum distance between any two points. Print the distance as **2 points floating point number**.

## Example

| Sample Input | Sample Output |
| ------------ | ------------- |
| 9 10 5       | 3.00          |
| 8 10 5       |               |
| 7 9 3        |               |
| 7 10 5       |               |
| 0 0 0        |               |
