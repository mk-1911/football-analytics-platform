-- Goal Timing Patterns

SELECT
    cg.club_id,
    c.name AS club_name,
    SUM(CASE WHEN ge.minute BETWEEN 0 AND 15 THEN 1 ELSE 0 END) AS goals_0_15,
    SUM(CASE WHEN ge.minute BETWEEN 16 AND 30 THEN 1 ELSE 0 END) AS goals_16_30,
    SUM(CASE WHEN ge.minute BETWEEN 31 AND 45 THEN 1 ELSE 0 END) AS goals_31_45,
    SUM(CASE WHEN ge.minute BETWEEN 46 AND 60 THEN 1 ELSE 0 END) AS goals_46_60,
    SUM(CASE WHEN ge.minute BETWEEN 61 AND 75 THEN 1 ELSE 0 END) AS goals_61_75,
    SUM(CASE WHEN ge.minute >= 76 THEN 1 ELSE 0 END) AS goals_76_plus
FROM game_events ge
JOIN club_games cg
    ON ge.club_id = cg.club_id
    AND ge.game_id = cg.game_id
JOIN clubs c
    ON cg.club_id = c.club_id
WHERE ge.type = 'Goals'
GROUP BY cg.club_id
LIMIT 10;