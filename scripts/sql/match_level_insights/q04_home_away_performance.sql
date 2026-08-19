-- Home vs Away Match Performance

WITH match_results AS (
    SELECT
        g.game_id,
        g.date,
        ht.name AS home_team,
        at.name AS away_team,
        g.home_club_goals,
        g.away_club_goals,
        CASE
            WHEN g.home_club_goals > g.away_club_goals THEN 3
            WHEN g.home_club_goals = g.away_club_goals THEN 1
            ELSE 0
        END AS home_points,
        CASE
            WHEN g.away_club_goals > g.home_club_goals THEN 3
            WHEN g.away_club_goals = g.home_club_goals THEN 1
            ELSE 0
        END AS away_points
    FROM games g
    JOIN clubs ht
        ON g.home_club_id = ht.club_id
    JOIN clubs at
        ON g.away_club_id = at.club_id
),

home_agg AS (
    SELECT
        home_team AS club,
        COUNT(*) AS matches_home,
        ROUND(AVG(home_points), 2) AS avg_points_home,
        ROUND(AVG(home_club_goals), 2) AS avg_scored_home,
        ROUND(AVG(away_club_goals), 2) AS avg_conceded_home
    FROM match_results
    GROUP BY home_team
),

away_agg AS (
    SELECT
        away_team AS club,
        COUNT(*) AS matches_away,
        ROUND(AVG(away_points), 2) AS avg_points_away,
        ROUND(AVG(away_club_goals), 2) AS avg_scored_away,
        ROUND(AVG(home_club_goals), 2) AS avg_conceded_away
    FROM match_results
    GROUP BY away_team
)

SELECT
    h.club,
    h.avg_points_home,
    a.avg_points_away,
    ROUND((h.avg_points_home - a.avg_points_away) /
          NULLIF(h.avg_points_home + a.avg_points_away, 0), 2) AS HAPI,
    h.avg_scored_home,
    h.avg_conceded_home,
    a.avg_scored_away,
    a.avg_conceded_away
FROM home_agg h
JOIN away_agg a
    ON h.club = a.club
ORDER BY HAPI DESC
LIMIT 20;