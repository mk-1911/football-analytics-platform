-- Most Valuable Players relative to Performance

WITH contrib AS (
	SELECT
		player_id,
		ROUND(SUM(goals + assists),2) AS total_contrib
	FROM appearances
	GROUP BY player_id
),

player_value AS (
	SELECT
		player_id,
		ROUND(AVG(market_value_in_eur),2) AS avg_value
	FROM player_valuations
	GROUP BY player_id
)

SELECT
	p.name,
	c.total_contrib,
	avg_value,
	ROUND(c.total_contrib / (pv.avg_value / 1000000), 2) AS contrib_per_million
FROM players p
JOIN contrib c
ON p.player_id = c.player_id
JOIN player_value pv
ON c.player_id = pv.player_id
ORDER BY contrib_per_million DESC
LIMIT 10;
