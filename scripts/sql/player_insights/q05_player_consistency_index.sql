-- Player Consistency Index

WITH per_season AS (
	SELECT
		a.player_id,
		g.season,
		SUM(a.goals + a.assists) * 90.0 / SUM(a.minutes_played) AS contrib_per_90
	FROM appearances a
	JOIN games g
	ON a.game_id = g.game_id
	WHERE a.minutes_played > 0
	GROUP BY a.player_id, g.season
),

stats AS (
	SELECT
		ps.player_id,
		AVG(ps.contrib_per_90) AS avg_contrib_per_90,
		AVG(ps.contrib_per_90 * ps.contrib_per_90) - (AVG(ps.contrib_per_90) * AVG(ps.contrib_per_90)) AS var_contrib_per_90
	FROM per_season ps
	GROUP BY ps.player_id
)

SELECT
	p.player_id,
	p.name,
	ROUND(s.avg_contrib_per_90,2) AS avg_contrib_per_90,
	ROUND(SQRT(s.var_contrib_per_90),2) AS sd_contrib_per90,
	ROUND(s.avg_contrib_per_90 / NULLIF(SQRT(s.var_contrib_per_90),0),3) AS consistency_index
FROM stats s
JOIN players p
	ON s.player_id = p.player_id
WHERE (
	SELECT COUNT(DISTINCT season)
	FROM per_season ps
	WHERE ps.player_id = s.player_id
) >= 3
GROUP BY p.player_id, p.name
ORDER BY consistency_index DESC
LIMIT 20;