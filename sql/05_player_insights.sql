-- =====================================================
-- PLAYER ANALYSIS
-- =====================================================

-- 1. Top Performing players by Goal Contribution per 90 minutes

select
	p.player_id,
	p.name,
	sum(a.goals + a.assists) * 90 / sum(minutes_played) as contributions_per_90
from appearances a
join players p
on p.player_id = a.player_id
group by p.player_id, p.name
HAVING SUM(a.minutes_played) >= 900
order by contributions_per_90 desc
LIMIT 10;


-- 2. Clutch Player Impact

WITH clutch_events AS (
    SELECT
        player_id,
        COUNT(*) AS clutch_goals
    FROM game_events
    WHERE type = "Goals"
      AND minute >= 75
    GROUP BY player_id
),

player_minutes AS (
    SELECT
        player_id,
        SUM(minutes_played) AS total_minutes
    FROM appearances
    GROUP BY player_id
)

SELECT
    p.name,
    c.clutch_goals,
    pm.total_minutes,
    ROUND(c.clutch_goals * 90.0 / pm.total_minutes, 2) AS clutch_per_90
FROM clutch_events c
JOIN player_minutes pm
    ON c.player_id = pm.player_id
JOIN players p
    ON p.player_id = c.player_id
WHERE pm.total_minutes >= 900
ORDER BY clutch_per_90 DESC
LIMIT 10;



-- 3. Most Valuable Players relative to Performance



with contrib as (
	select
		player_id,
		round(sum(goals + assists),2) as total_contrib
	from appearances
	group by player_id
),

player_value as (
	select
		player_id,
		round(avg(market_value_in_eur),2) as avg_value
	from player_valuations
	group by player_id
)

select
	p.name,
	c.total_contrib,
	avg_value,
	round(c.total_contrib / (pv.avg_value / 1000000), 2) as contrib_per_million
from players p
join contrib c
on p.player_id = c.player_id
join player_value pv
on c.player_id = pv.player_id
order by contrib_per_million desc
LIMIT 10;


-- 4. Positional Impact on Goal Involvement

select
	p.position,
	sum(a.goals + a.assists) as total_contrib,
	round(sum(a.goals + a.assists) * 1.0 / count(distinct a.player_id),2) as avg_contrib_per_player
from appearances a
join players p
on a.player_id = p.player_id
group by p.position
order by avg_contrib_per_player desc;


-- 5. Player Consistency Index


with per_season as (
	select
		a.player_id,
		g.season,
		sum(a.goals + a.assists) * 90.0 / sum(a.minutes_played) as contrib_per_90
	from appearances a
	join games g
	on a.game_id = g.game_id
	where a.minutes_played > 0
	group by a.player_id, g.season
),

stats as (
	select
		ps.player_id,
		avg(ps.contrib_per_90) as avg_contrib_per_90,
		avg(ps.contrib_per_90 * ps.contrib_per_90) - (avg(ps.contrib_per_90) * avg(ps.contrib_per_90)) as var_contrib_per_90
	from per_season ps
	group by ps.player_id
)

select
	p.player_id,
	p.name,
	round(s.avg_contrib_per_90,2) as avg_contrib_per_90,
	round(sqrt(s.var_contrib_per_90),2) as sd_contrib_per90,
	round(s.avg_contrib_per_90 / nullif(sqrt(s.var_contrib_per_90),0),3) as consistency_index
from stats s
join players p
	on s.player_id = p.player_id
where (
	select count(distinct season)
	from per_season ps
	where ps.player_id = s.player_id
) >= 3
group by p.player_id, p.name
order by consistency_index desc
LIMIT 20;


-- 6. Impact on Close Matches


WITH tight_games AS (
	SELECT
		game_id
	FROM games
	WHERE ABS(home_club_goals - away_club_goals) <= 1
),

player_impact AS (
	SELECT
		a.player_id,
		SUM(a.goals + a.assists) AS tight_contrib,
		SUM(a.minutes_played) AS tight_minutes
	FROM appearances a
	JOIN tight_games g
	ON a.game_id = g.game_id
	GROUP BY a.player_id
)

SELECT
	p.name,
	tight_contrib,
	tight_minutes,
	ROUND(tight_contrib * 90.0 / NULLIF(tight_minutes,0),2) AS contrib_per_90
FROM player_impact pi
JOIN players p
ON p.player_id = pi.player_id
ORDER BY contrib_per_90 DESC
LIMIT 20;


-- 7. Durability Index - Players who contribute the most while staying available


WITH player_stats AS (
	SELECT
		player_id,
		SUM(goals + assists) AS total_contrib,
		SUM(minutes_played) AS total_minutes,
		SUM(goals + assists) * 90.0 / NULLIF(SUM(minutes_played),0) AS contrib_per_90
	FROM appearances
	WHERE minutes_played > 0
	GROUP BY player_id
),

max_minutes AS (
	SELECT
		MAX(total_minutes) AS max_minutes
	FROM player_stats
)

SELECT
	p.name,
	ps.total_contrib,
	ps.total_minutes,
	ROUND(ps.contrib_per_90, 2) AS contrib_per_90,
	ROUND(ps.contrib_per_90 * (ps.total_minutes * 1.0 / mm.max_minutes), 2) AS durability_index
FROM player_stats ps
JOIN players p
ON p.player_id = ps.player_id
CROSS JOIN max_minutes mm
ORDER BY durability_index DESC
LIMIT 20;