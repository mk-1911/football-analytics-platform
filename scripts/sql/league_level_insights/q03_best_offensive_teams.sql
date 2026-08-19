-- Best Offensive Teams

SELECT
    g.season,
    c.name AS club_name,
    ROUND(SUM(cg.own_goals) * 1.0 / COUNT(DISTINCT g.game_id), 2) AS goals_per_match
FROM games g
JOIN club_games cg
    ON g.game_id = cg.game_id
JOIN clubs c
    ON c.club_id = cg.club_id
GROUP BY g.season, c.name
ORDER BY goals_per_match DESC
LIMIT 10;