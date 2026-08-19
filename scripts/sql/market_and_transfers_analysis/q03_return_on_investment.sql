-- Return On Player Investment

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