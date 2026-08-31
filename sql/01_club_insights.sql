-- =====================================================
-- CLUB-LEVEL ANALYSIS
-- =====================================================

-- 1. Goals per Game Efficiency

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


-- 2. Home Away Difference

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


-- 3. Club Performance Consistency


WITH club_season_points AS (
	SELECT
		c.club_id,
		c.name,
		g.season,
		SUM(CASE WHEN cg.own_goals > cg.opponent_goals THEN 3
				WHEN cg.own_goals = cg.opponent_goals THEN 1
				ELSE 0 END) AS points_per_season
	FROM clubs c
	JOIN club_games cg
	ON c.club_id = cg.club_id
	JOIN games g
	ON g.game_id = cg.game_id
	GROUP BY c.club_id, c.name, g.season
)

SELECT
	name,
	ROUND(AVG(points_per_season), 2) AS avg_points,
	ROUND(MAX(points_per_season) - MIN(points_per_season), 2) AS points_range,
	ROUND((MAX(points_per_season) - MIN(points_per_season)) / AVG(points_per_season), 2) AS consistency_index
FROM club_season_points
GROUP BY name
ORDER BY consistency_index DESC
LIMIT 10;



-- 4. Top Players Reliance

WITH player_stats AS (
	SELECT
		a.player_club_id AS club_id,
		p.name AS player_name,
		SUM(a.goals + a.assists) AS total_player_contrib
	FROM players p
	JOIN appearances a
	ON p.player_id = a.player_id
	GROUP BY a.player_id, p.name
),

club_contrib AS (

	SELECT
		a.player_club_id AS club_id,
		SUM(a.goals + a.assists) AS total_club_contrib
	FROM appearances a
	GROUP BY a.player_club_id
),

player_share AS (
	SELECT
		ps.club_id,
		c.name AS club_name,
		ps.player_name,
		ps.total_player_contrib,
		cc.total_club_contrib,
		ROUND((CAST(ps.total_player_contrib AS FLOAT) / cc.total_club_contrib) * 100, 2) AS share_pct
	FROM club_contrib cc
	JOIN player_stats ps
	ON ps.club_id = cc.club_id
	JOIN clubs c
	ON ps.club_id = c.club_id
),

max_share_per_club AS (
	SELECT
		club_id,
		MAX(share_pct) AS max_share
	FROM player_share
	GROUP BY club_id
)

SELECT
	ps.club_id,
	ps.club_name,
	ps.player_name,
	ps.total_player_contrib,
	ps.total_club_contrib,
	ps.share_pct AS player_dependency_index
FROM player_share ps
JOIN max_share_per_club ms
ON ps.club_id = ms.club_id
AND ps.share_pct = ms.max_share
ORDER BY player_dependency_index DESC
LIMIT 10;


-- 5. Squad Depth Efficiency


WITH player_contrib AS (
	SELECT
		player_id,
		player_club_id AS club_id,
		SUM(goals + assists) AS contrib
	FROM appearances
	GROUP BY player_id, player_club_id
),

club_total AS (
	SELECT
		club_id,
		SUM(contrib) AS total_contrib
	FROM player_contrib
	GROUP BY club_id
),

top5_players AS (
	SELECT
		club_id,
		SUM(contrib) AS top5_contrib
	FROM (
		SELECT
			club_id,
			contrib,
			ROW_NUMBER() OVER(PARTITION BY club_id ORDER BY contrib DESC) AS rn
		FROM player_contrib
		)
	WHERE rn <= 5
	GROUP BY club_id
)

SELECT
	c.name AS club_name,
	ROUND(t.top5_contrib * 100.0 / ct.total_contrib, 2) AS squad_dependency_index
FROM top5_players t
JOIN club_total ct
ON t.club_id = ct.club_id
JOIN clubs c
ON ct.club_id = c.club_id
WHERE ct.total_contrib >= 20
ORDER BY squad_dependency_index DESC
LIMIT 10;



-- 6. Club Performance Improvement


WITH club_season_points AS (
	SELECT
		c.club_id,
		c.name AS club_name,
		g.season,
		SUM(
			CASE
				WHEN cg.own_goals > cg.opponent_goals THEN 3
				WHEN cg.own_goals = cg.opponent_goals THEN 1
				ELSE 0
			END
		) AS points
	FROM clubs c
	JOIN club_games cg
	ON c.club_id = cg.club_id
	JOIN games g
	ON g.game_id = cg.game_id
	GROUP BY c.club_id, c.name, g.season
),

improvement AS (
	SELECT
		club_id,
		club_name,
		MIN(season) AS first_season,
		MAX(season) AS last_season,
		MIN(points) AS min_points,
		MAX(points) AS max_points,
		(MAX(points) - MIN(points)) * 1.0 / MIN(points) AS growth_rate
	FROM club_season_points
	GROUP BY club_id, club_name
	HAVING COUNT(DISTINCT season) > 1 AND MIN(points) > 0
)

SELECT
	club_name,
	first_season,
	last_season,
	min_points,
	max_points,
	ROUND(growth_rate, 2) AS growth_rate
FROM improvement
ORDER BY growth_rate DESC
LIMIT 10;