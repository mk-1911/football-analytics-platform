-- =====================================================
-- MARKET-TRANSFER ANALYSIS
-- =====================================================

-- 1. Inflation Over Time



WITH yearly_avg AS (
    SELECT
        transfer_season AS season,
        AVG(transfer_fee) AS avg_fee
    FROM transfers
    WHERE transfer_fee IS NOT NULL
    GROUP BY transfer_season
	HAVING AVG(transfer_fee) > 0
)

SELECT
    season,
    ROUND(avg_fee, 2) AS average_transfer_fee,
    ROUND(((avg_fee - LAG(avg_fee) OVER (ORDER BY season)) / LAG(avg_fee) OVER (ORDER BY season)) * 100, 2) AS inflation_rate
FROM yearly_avg
ORDER BY inflation_rate DESC
LIMIT 10;


-- 2. Net Transfer Spending

WITH spending AS (
	SELECT
		transfer_season AS season,
		to_club_id AS club_id,
		to_club_name AS club_name,
		SUM(transfer_fee) AS total_spent
	FROM transfers
	WHERE transfer_fee > 0
	GROUP BY transfer_season, to_club_id, to_club_name
),

income AS (
	SELECT
		transfer_season AS season,
		from_club_id AS club_id,
		from_club_name AS club_name,
		SUM(transfer_fee) AS total_earned
	FROM transfers
	WHERE transfer_fee > 0
	GROUP BY transfer_season, from_club_id, from_club_name
),

net_spending AS (
	SELECT
		COALESCE(s.season, i.season) AS season,
		COALESCE(s.club_id, i.club_id) AS club_id,
		COALESCE(s.club_name, i.club_name) AS club_name,
		COALESCE(s.total_spent, 0) AS total_spent,
		COALESCE(i.total_earned, 0) AS total_earned,
		COALESCE(s.total_spent, 0) - COALESCE(i.total_earned, 0) AS net_spend
	FROM spending s
	FULL OUTER JOIN income i
		ON s.club_id = i.club_id AND s.season = i.season
)

SELECT
	season,
	club_name,
	ROUND(total_spent / 1000000.0, 2) AS total_spent_millions,
	ROUND(total_earned / 1000000.0, 2) AS total_earned_millions,
	ROUND(net_spend / 1000000.0, 2) AS net_spend_millions
FROM net_spending
ORDER BY net_spend DESC
LIMIT 20;



-- 3. Return On Player Investment

WITH purchases AS (
	SELECT
		player_id,
		player_name,
		to_club_id AS club_id,
		to_club_name As club_name,
		transfer_season AS buy_season,
		transfer_fee AS buy_fee,
		ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY transfer_season ASC) AS rn_buy
	FROM transfers
	WHERE transfer_fee > 100000 AND transfer_fee IS NOT NULL
),

sales AS (
	SELECT
		player_id,
		player_name,
		from_club_id AS club_id,
		from_club_name AS club_name,
		transfer_season AS sell_season,
		transfer_fee AS sell_fee,
		ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY transfer_season ASC) AS rn_sell
	FROM transfers
	WHERE transfer_fee > 100000 AND transfer_fee IS NOT NULL
),

roi_calc AS (
	SELECT
		p.player_id,
		p.player_name,
		p.club_name AS buying_club,
		s.club_name AS selling_club,
		p.buy_season,
		s.sell_season,
		p.buy_fee,
		s.sell_fee,
		ROUND((s.sell_fee - p.buy_fee) / NULLIF(p.buy_fee, 0) * 100, 2) AS roi_percent,
		ROUND((s.sell_fee - p.buy_fee) / 1000000.0, 2) AS profit_million
	FROM purchases p
	JOIN sales s
		ON p.player_id = s.player_id
		AND s.sell_season > p.buy_season
)

SELECT
	player_name,
	buying_club,
	selling_club,
	buy_season,
	sell_season,
	ROUND(buy_fee / 1000000.0, 2) AS buy_fee_million,
	ROUND(sell_fee / 1000000.0, 2) AS sell_fee_million,
	profit_million,
	roi_percent
FROM roi_calc
ORDER BY roi_percent DESC
LIMIT 20;




-- 4. Top Transfer Spending Seasons

WITH seasonal_spending AS (
	SELECT
		transfer_season AS season,
		ROUND(SUM(COALESCE(transfer_fee,0)) / 1000000.0,2) AS total_spent_in_millions
	FROM transfers
	WHERE transfer_fee IS NOT NULL AND transfer_fee > 0
	GROUP BY transfer_season
)

SELECT
	season,
	total_spent_in_millions
FROM seasonal_spending
WHERE total_spent_in_millions > 0
ORDER BY total_spent_in_millions DESC
LIMIT 20;