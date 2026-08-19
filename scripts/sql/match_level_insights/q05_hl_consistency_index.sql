WITH match_importance AS (
    SELECT
        g.game_id,
        g.season,
        cg.club_id,
        CASE
            WHEN ABS(cg.own_goals - cg.opponent_goals) <= 1 THEN 1
            ELSE 0
        END AS high_leverage
    FROM games g
    JOIN club_games cg
        ON g.game_id = cg.game_id
),

player_match_contrib AS (
    SELECT
        a.player_id,
        p.name AS player_name,
        a.player_club_id AS club_id,
        a.game_id,
        SUM(a.goals + a.assists) AS contrib
    FROM appearances a
    JOIN players p
        ON p.player_id = a.player_id
    JOIN match_importance mi
        ON mi.game_id = a.game_id
    WHERE mi.high_leverage = 1
    GROUP BY a.player_id, p.name, a.player_club_id, a.game_id
),


player_consistency AS (
    SELECT
        pmc.player_id,
        pmc.player_name,
        pmc.club_id,
        COUNT(DISTINCT pmc.game_id) AS hl_matches,
        SUM(CASE WHEN pmc.contrib > 0 THEN 1 ELSE 0 END) AS matches_with_contrib
    FROM player_match_contrib pmc
    GROUP BY pmc.player_id, pmc.player_name, pmc.club_id
)

SELECT
    pc.player_name,
    c.name AS club_name,
    pc.hl_matches,
    pc.matches_with_contrib,
    ROUND(pc.matches_with_contrib * 100.0 / pc.hl_matches, 2) AS consistency_index
FROM player_consistency pc
JOIN clubs c
    ON pc.club_id = c.club_id
WHERE pc.hl_matches >= 5
ORDER BY consistency_index DESC
LIMIT 20;