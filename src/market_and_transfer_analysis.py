from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, PercentFormatter


MAIN_DIR = Path("../results/market_and_transfers_analysis")

def inflation_over_time():


    # load data
    file_path = MAIN_DIR / "q01_inflation_over_time.csv"
    df = pd.read_csv(file_path)

    fig, ax1 = plt.subplots(figsize=(14,7))

    ax1.plot(
        df["season"],
        df["average_transfer_fee"],
        marker='o',
        linewidth=2.5,
        label="Average Transfer Fee"
    )

    ax1.set_xlabel("Season", fontsize=12)
    ax1.set_ylabel("Average Transfer Fee", fontsize=12)


    ax1.yaxis.set_major_formatter(
        FuncFormatter(lambda x, pos: f"{x:,.2f}")
    )

    ax2 = ax1.twinx()


    ax2.plot(
        df["season"],
        df["inflation_rate"],
        marker='o',
        linewidth=2.5,
        linestyle="--",
        label="Inflation Rate"
    )

    ax2.set_ylabel("Inflation Rate (%)", fontsize=12)


    ax2.yaxis.set_major_formatter(
        PercentFormatter(100)
    )


    plt.title("Transfer Market Inflation Over Time", fontsize=16, weight='bold')

    lines_1, labels_1 = ax1.get_legend_handles_labels()
    lines_2, labels_2 = ax2.get_legend_handles_labels()

    ax1.legend(
        lines_1 + lines_2,
        labels_1 + labels_2,
        loc='upper left',
    )

    ax1.set_xticks(df["season"][::2])
    ax1.set_xticklabels(
        df["season"][::2],
        rotation=45,
        ha="right"
    )

    ax1.grid(
        axis="y",
        linestyle='--',
        alpha=0.3
    )

    plt.tight_layout()
    plt.show()


def net_transfer_spending():

    #load data
    file_path = MAIN_DIR / "q02_net_transfer_spending.csv"
    df = pd.read_csv(file_path)

    df["club_season"] = (
            df["club_name"] + " (" + df["season"].astype(str) + ")"
    )

    colors = [
        "seagreen" if value < 0 else "firebrick"
        for value in df["net_spend_millions"]
    ]

    plt.figure(figsize=(12, 7))

    bars = plt.barh(
            df["club_season"],
            df["net_spend_millions"],
            color=colors
    )

    plt.axvline(
        0,
        color="black",
        linewidth=1
    )

    for bar in bars:
        width = bar.get_width()

        if width >= 0:
            plt.text(
                width + 1,
                bar.get_y() + bar.get_height() / 2,
                f"{width:.1f}M",
                va="center",
                ha="left",
                fontsize=9
            )
        else:
            plt.text(
                width - 1,
                bar.get_y() + bar.get_height() / 2,
                f"{width:.1f}M",
                va="center",
                ha="right",
                fontsize=9
            )



    plt.xlabel('Net Transfer Spending (€M)', fontsize=12)
    plt.ylabel('Club', fontsize=12)
    plt.title('Top Net-Spending Clubs', fontsize=16, weight='bold')

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def roi():

    #load data
    file_path = MAIN_DIR / "q03_return_on_investment.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 8))

    bars = plt.barh(
        df["player_name"],
        df["roi_percent"],
        color="seagreen"
    )

    plt.axvline(
        0,
        color="black",
        linewidth=1
    )

    for bar in bars:
        width = bar.get_width()

        plt.text(
            width + (width * 0.01),
            bar.get_y() + bar.get_height() / 2,
            f"{width:,.0f}",
            va="center",
            ha="left",
            fontsize=9
        )

    plt.xlabel('Return On Investment (%)', fontsize=12)
    plt.ylabel('Player', fontsize=12)
    plt.title('Top Transfer ROI Players', fontsize=16, weight='bold')

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def top_transfer_spending_season():

    #load data
    file_path = MAIN_DIR / "q04_top_transfer_spending_season.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 8))

    bars = plt.barh(
        df["season"],
        df["total_spent_in_millions"],
        color="steelblue"
    )

    plt.axvline(
        0,
        color="black",
        linewidth=1
    )

    for bar in bars:
        width = bar.get_width()

        plt.text(
            width + 10,
            bar.get_y() + bar.get_height() / 2,
            f"{width:,.0f}M",
            va="center",
            ha="left",
            fontsize=9
        )

    plt.xlabel('Total Transfer Spending (€M)', fontsize=12)
    plt.ylabel('Season', fontsize=12)
    plt.title('Top 10 Transfer Spending Seasons', fontsize=16, weight='bold')

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()



if __name__ == '__main__':
    inflation_over_time()
    net_transfer_spending()
    roi()
    top_transfer_spending_season()