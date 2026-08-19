-- Close Match Impact

WITH close_matches AS (
    SELECT
        g.game_id
    FROM games g
    JOIN club_games cg_home
        ON g.game_id = cg_home.game_id AND cg_home.hosting = 'Home'
    JOIN club_games cg_away
        ON g.game_id = cg_away.game_id AND cg_away.hosting = 'Away'
    WHERE ABS(cg_home.own_goals - cg_away.own_goals) = 1
)

SELECT
    p.name,
    SUM(a.goals + a.assists) AS contrib_in_close
FROM appearances a
JOIN players p
    ON a.player_id = p.player_id
JOIN close_matches cm
    ON cm.game_id = a.game_id
GROUP BY p.name
ORDER BY contrib_in_close DESC
LIMIT 10;