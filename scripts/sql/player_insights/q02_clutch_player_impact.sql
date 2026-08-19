-- Clutch Player Impact

WITH clutch_events AS (
	SELECT
		player_id,
		COUNT(*) AS clutch_goals
	FROM game_events
	WHERE type = "Goals"
	AND minute >= 75
	GROUP BY player_id
),

player_minutes AS (
	SELECT
		player_id,
		SUM(minutes_played) AS total_minutes
	FROM appearances
	GROUP BY player_id
)

SELECT
	p.name,
	c.clutch_goals,
	pm.total_minutes,
	ROUND(c.clutch_goals * 90.0 / pm.total_minutes, 2) AS clutch_per_90
FROM clutch_events c
JOIN player_minutes pm
ON c.player_id = pm.player_id
JOIN players p
ON p.player_id = c.player_id
ORDER BY clutch_per_90 DESC
LIMIT 10;