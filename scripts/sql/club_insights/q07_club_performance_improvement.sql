-- Club Performance Improvement

WITH club_season_points AS (
	SELECT
		c.club_id,
		c.name AS club_name,
		g.season,
		SUM(
			CASE
				WHEN cg.own_goals > cg.opponent_goals THEN 3
				WHEN cg.own_goals = cg.opponent_goals THEN 1
				ELSE 0
			END
		) AS points
	FROM clubs c
	JOIN club_games cg
	ON c.club_id = cg.club_id
	JOIN games g
	ON g.game_id = cg.game_id
	GROUP BY c.club_id, c.name, g.season
),

improvement AS (
	SELECT
		club_id,
		club_name,
		MIN(season) AS first_season,
		MAX(season) AS last_season,
		MIN(points) AS min_points,
		MAX(points) AS max_points,
		(MAX(points) - MIN(points)) * 1.0 / MIN(points) AS growth_rate
	FROM club_season_points
	GROUP BY club_id, club_name
	HAVING COUNT(DISTINCT season) > 1 AND MIN(points) > 0
)

SELECT
	club_name,
	first_season,
	last_season,
	min_points,
	max_points,
	ROUND(growth_rate, 2) AS growth_rate
FROM improvement
ORDER BY growth_rate DESC
LIMIT 10;