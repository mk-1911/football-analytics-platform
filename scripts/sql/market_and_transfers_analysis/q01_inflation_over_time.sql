-- Transfer Market Inflation Over Time

WITH yearly_avg AS (
    SELECT
        transfer_season AS season,
        AVG(transfer_fee) AS avg_fee
    FROM transfers
    WHERE transfer_fee IS NOT NULL
    GROUP BY transfer_season
	HAVING AVG(transfer_fee) > 0
)

SELECT
    season,
    ROUND(avg_fee, 2) AS average_transfer_fee,
    ROUND(((avg_fee - LAG(avg_fee) OVER (ORDER BY season)) / LAG(avg_fee) OVER (ORDER BY season)) * 100, 2) AS inflation_rate
FROM yearly_avg
ORDER BY inflation_rate DESC
LIMIT 10;