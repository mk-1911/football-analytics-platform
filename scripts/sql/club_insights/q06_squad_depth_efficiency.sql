-- Squad Depth and Rotation Efficiency

WITH player_contrib AS (
	SELECT
		player_id,
		player_club_id AS club_id,
		SUM(goals + assists) AS contrib
	FROM appearances
	GROUP BY player_id, player_club_id
),

club_total AS (
	SELECT
		club_id,
		SUM(contrib) AS total_contrib
	FROM player_contrib
	GROUP BY club_id
),

top5_players AS (
	SELECT
		club_id,
		SUM(contrib) AS top5_contrib
	FROM (
		SELECT
			club_id,
			contrib,
			ROW_NUMBER() OVER(PARTITION BY club_id ORDER BY contrib DESC) AS rn
		FROM player_contrib
		)
	WHERE rn <= 5
	GROUP BY club_id
)

SELECT
	c.name AS club_name,
	ROUND(t.top5_contrib * 100.0 / ct.total_contrib, 2) AS squad_dependency_index
FROM top5_players t
JOIN club_total ct
ON t.club_id = ct.club_id
JOIN clubs c
ON ct.club_id = c.club_id
WHERE ct.total_contrib >= 20
ORDER BY squad_dependency_index DESC
LIMIT 10;