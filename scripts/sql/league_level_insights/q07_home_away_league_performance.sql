-- Home vs Away League Performance

WITH home_away_stats AS (
    SELECT
        g.season,
        cg.hosting,
        c.name AS club_name,
        COUNT(*) AS matches_played,
        SUM(CASE WHEN cg.own_goals > cg.opponent_goals THEN 1 ELSE 0 END) AS wins
    FROM games g
    JOIN club_games cg
        ON g.game_id = cg.game_id
    JOIN clubs c
        ON c.club_id = cg.club_id
    GROUP BY g.season, cg.hosting, c.name
)

SELECT
    season,
    club_name,
    hosting,
    ROUND((wins * 100.0) / matches_played, 2) AS win_percentage
FROM home_away_stats
ORDER BY season, club_name, hosting;