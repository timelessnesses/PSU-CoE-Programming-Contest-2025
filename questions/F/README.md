# Problem F: Olympic Games Ranking

Leaderboard of the Olympic Games shows each country that participated in the Olympics in the order of their ranking. It counts gold medals, silver medals and bronze medals respectively. Team that got more medals will get a higher ranking, if teams got same ranking by the number of medals they got, they will then get ranking by their gold, silver and bronze medals respectively, and if that didn't solved the problem, the last resort will be sort them by their country code.

Country code is a three-letter code that is used to identify the country. Example being "USA" is the country code for the United States of America, THA is the country code for Thailand, etc.

![Olympic Games Ranking](./olympics_ex_doc.jpg)
>> Fig F. An example table of the Olympic Games Ranking.

Write a program that receives country code and the number of gold, silver and bronze medals from each countries and ranks them and prints the table of the ranking.

## Input

- First line will be a positive integer **N** (1 <= N <= 200) of countries that participated in the Olympics.
- Second line until N + 1 line will be the data of each country in the format of country code, gold, silver and bronze medals respectively. Example is **JPN 10 5 11**.

## Output

Prints the ranking of each countries in **N** lines from the ranking priority we described, each lines will be in this format:  
**Ranking number**: **Country Code** **Gold Medals** **Silver Medals** **Bronze Medals** **Total Medals**

## Example

| Sample Input | Sample Output      |
| ------------ | ------------------ |
| 8            | 1: USA 21 30 28 79 |
| JPN 10 5 11  | 2: CHN 21 18 14 53 |
| THA 1 1 1    | 3: FRA 13 16 19 48 |
| KOR 11 8 7   | 4: AUS 13 12 8 33  |
| USA 21 30 28 | 5: GBR 12 13 17 42 |
| FRA 13 16 19 | 6: KOR 11 8 7 26   |
| CHN 21 18 14 | 7: JPN 10 5 11 26  |
| GBR 12 13 17 | 8: THA 1 1 1 3     |
| AUS 13 12 8  |                    |
