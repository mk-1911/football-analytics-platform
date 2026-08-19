-- Reliance on Top Players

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