-- Consistency of Club Performance

WITH club_season_points AS (
	SELECT
		c.club_id,
		c.name,
		g.season,
		SUM(CASE WHEN cg.own_goals > cg.opponent_goals THEN 3
				WHEN cg.own_goals = cg.opponent_goals THEN 1
				ELSE 0 END) AS points_per_season
	FROM clubs c
	JOIN club_games cg
	ON c.club_id = cg.club_id
	JOIN games g
	ON g.game_id = cg.game_id
	GROUP BY c.club_id, c.name, g.season
)

SELECT
	name,
	ROUND(AVG(points_per_season), 2) AS avg_points,
	ROUND(MAX(points_per_season) - MIN(points_per_season), 2) AS points_range,
	ROUND((MAX(points_per_season) - MIN(points_per_season)) / AVG(points_per_season), 2) AS consistency_index
FROM club_season_points
GROUP BY name
ORDER BY consistency_index DESC
LIMIT 10;
