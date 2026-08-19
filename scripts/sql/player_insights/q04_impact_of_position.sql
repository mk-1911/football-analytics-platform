-- Positional Impact on Goal Involvement

SELECT
	p.position,
	SUM(a.goals + a.assists) AS total_contrib,
	ROUND(SUM(a.goals + a.assists) * 1.0 / COUNT(DISTINCT a.player_id),2) AS avg_contrib_per_player
FROM appearances a
JOIN players p
ON a.player_id = p.player_id
GROUP BY p.position
ORDER BY avg_contrib_per_player DESC;