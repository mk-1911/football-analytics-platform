-- Most Intense Matches
WITH match_goals AS (
    SELECT
        game_id,
        COUNT(*) AS total_goals
    FROM game_events
    WHERE type = 'Goals'
    GROUP BY game_id
)
SELECT
    mg.game_id,
    g.date,
    ht.name AS home_team,
    at.name AS away_team,
    mg.total_goals
FROM match_goals mg
JOIN games g
    ON mg.game_id = g.game_id
JOIN clubs ht
    ON g.home_club_id = ht.club_id
JOIN clubs at
    ON g.away_club_id = at.club_id
ORDER BY mg.total_goals DESC
LIMIT 10;