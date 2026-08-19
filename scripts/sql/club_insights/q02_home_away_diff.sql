-- Home vs Away Dominance

SELECT
	c.name,
	ROUND(AVG(CASE WHEN cg.hosting = 'Home' THEN cg.own_goals END),2) AS avg_home_goals,
	ROUND(AVG(CASE WHEN cg.hosting = 'Away' THEN cg.own_goals END),2) AS avg_away_goals,
	ROUND(AVG(CASE WHEN cg.hosting = 'Home' THEN cg.own_goals END) -
			AVG(CASE WHEN cg.hosting = 'Away' THEN cg.own_goals END),2) AS home_away_diff
FROM clubs c
JOIN club_games cg
ON c.club_id = cg.club_id
JOIN games g
ON cg.game_id = g.game_id
WHERE g.season >= 2020
GROUP BY c.name
ORDER BY home_away_diff DESC
LIMIT 10;
	