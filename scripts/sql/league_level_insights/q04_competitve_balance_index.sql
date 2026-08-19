-- Competitive Balance Index

WITH season_points AS (
    SELECT
        g.season,
        c.name AS club_name,
        SUM(CASE WHEN (cg.own_goals > cg.opponent_goals) THEN 3
                WHEN (cg.own_goals = cg.opponent_goals) THEN 1
                ELSE 0
        END) AS points
    FROM games g
    JOIN club_games cg
        ON g.game_id = cg.game_id
    JOIN clubs c
        ON c.club_id = cg.club_id
    GROUP BY g.season, c.name
)

SELECT
    season,
    ROUND(STDEV(points), 2) AS points_stddev
FROM season_points
GROUP BY season
ORDER BY points_stddev
LIMIT 20;