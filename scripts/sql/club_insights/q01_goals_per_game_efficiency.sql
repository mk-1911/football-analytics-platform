-- Goals per game efficiency

SELECT
	c.name,
	ROUND(AVG(cg.own_goals),2) AS avg_goals_per_match
FROM clubs c
JOIN club_games cg
ON c.club_id = cg.club_id
JOIN games g
ON g.game_id = cg.game_id

WHERE g.season >= 2020
GROUP BY c.name
ORDER BY avg_goals_per_match ASC
LIMIT 10;