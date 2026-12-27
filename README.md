Food in the EU costs 40% more than in 2019, and eggs cost 63% more. This dataset follows shop prices of 15 foods, from eggs and coffee to bread and butter, in 35 European countries, month by month since 2017.

## What stands out

- **Of the 15 foods here, eggs, chocolate and coffee have gone up most in the EU**, by 63%, 59% and 55%.
- **Butter has come back down.** It is 19% below its peak in January 2025, though still 23% above 2019.
- **Potatoes, butter and pasta have gone up least**, by 21%, 23% and 30%. Potatoes are cheap in autumn: against November 2019 they are up 28%.
- **Food is up 72% in Hungary, 42% in Germany, 29% in France** and only 4% in Switzerland.
- **Coffee costs about twice as much in Finland and Sweden**, and so do eggs in Montenegro and Bulgaria. In Slovakia eggs cost two and a half times as much.

These figures compare November 2026 with the average of 2019.

## Data

`data/monthly.csv`: one row per country and month, with a price index for all food and for 15 products. The average of 2019 is 100, so 163 means 63% dearer than in 2019.

## Caveats

- **These are indexes, not prices.** They don't say what a dozen eggs costs, or where food is dearest.
- **Nothing is adjusted for general inflation**, and each country is in its own currency. In Turkey food costs about 13 times as much as in 2019, while the lira lost nearly nine tenths of its value against the euro.
- **Fresh products swing with the season**, so compare the same month of different years.
- **Product groups are Eurostat's.** Coffee includes substitutes and is a drink, so it is not part of all food. Vegetable oils include olive oil, and potatoes include other tubers.
- **Eurostat changed its product groups in early 2026** and recalculated earlier years. It warns that some series may still have a break in January 2026.
- **Whole milk is blank** for Finland, Latvia, Malta, Norway and Sweden, and Norway has all food, fruit and vegetables only, because its other figures start in 2026.
- **The United Kingdom is not in Eurostat's table.**

## Source and licence

Eurostat, [Harmonised index of consumer prices](https://doi.org/10.2908/PRC_HICP_MINR), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We set each index to 100 for 2019; Eurostat is not responsible for the result.

See also [US prices of eggs, milk and other groceries](https://datahub.io/core/us-average-prices), [world food prices](https://datahub.io/core/food-price-index), [EU prices of olive oil, butter and milk before they reach the shops](https://datahub.io/core/olive-oil-butter-milk-prices) and [EU inflation](https://datahub.io/core/eu-inflation-monthly).

## Upkeep

Updated monthly: Eurostat publishes the full figures in the middle of each month for the month before (January's come in late February), and a job fetches and checks them. Figures quoted here run to November 2026.
