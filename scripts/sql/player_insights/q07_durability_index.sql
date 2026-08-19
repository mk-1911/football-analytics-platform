-- Durability Index - Players who contribute the most while staying available

WITH player_stats AS (
	SELECT
		player_id,
		SUM(goals + assists) AS total_contrib,
		SUM(minutes_played) AS total_minutes,
		SUM(goals + assists) * 90.0 / NULLIF(SUM(minutes_played),0) AS contrib_per_90
	FROM appearances
	WHERE minutes_played > 0
	GROUP BY player_id
),

max_minutes AS (
	SELECT
		MAX(total_minutes) AS max_minutes
	FROM player_stats
)

SELECT
	p.name,
	ps.total_contrib,
	ps.total_minutes,
	ROUND(ps.contrib_per_90, 2) AS contrib_per_90,
	ROUND(ps.contrib_per_90 * (ps.total_minutes * 1.0 / mm.max_minutes), 2) AS durability_index
FROM player_stats ps
JOIN players p
ON p.player_id = ps.player_id
CROSS JOIN max_minutes mm
ORDER BY durability_index DESC
LIMIT 20;