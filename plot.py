import pandas as pd
import matplotlib.pyplot as plt

# ── Global Plot Styling ─────────────────────────────────────────────────────────
# Set once so all four figures share consistent font sizes, line weight, and
# figure dimensions rather than needing per-plot adjustments.

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "legend.fontsize": 11,
    "lines.linewidth": 2,
    "figure.figsize": (7, 5)
})

# ── Load Data ──────────────────────────────────────────────────────────────────

df = pd.read_csv("results.csv")

# ── Cost Calculation ───────────────────────────────────────────────────────────
# Update ETH_PRICE_USD to actual rate on the day you ran the experiment

GAS_PRICE_GWEI = 20
ETH_PRICE_USD  = 1987.68  # UPDATE to actual ETH/USD rate on experiment date(as on 28-march)

df["cost_usd"] = df["total_gas"] * GAS_PRICE_GWEI * 1e-9 * ETH_PRICE_USD

# ── Average Duplicate Runs ─────────────────────────────────────────────────────
# Compute both mean and standard deviation per workload; SD is used to draw
# error bars on the performance figures (Section IV.A / item 27 of the
# reviewer response explains what these represent).

df_mean = df.groupby("workload", as_index=False).mean()
df_std  = df.groupby("workload", as_index=False).std()
df = df_mean  # keep existing variable name for the rest of the script

# ── Shared Settings ────────────────────────────────────────────────────────────

X_TICKS  = [100, 1000, 10000, 50000]
X_LABELS = ["100", "1k", "10k", "50k"]

COLOR_TRADITIONAL = "#1f77b4"
COLOR_BLOCKCHAIN  = "#ff7f0e"

GRID_STYLE   = {"linestyle": "--", "alpha": 0.6}
MARKER_SIZE  = 8
ANNOT_OFFSET = 10   # vertical offset in points for annotations


# ── Annotation Helper ──────────────────────────────────────────────────────────

def annotate_points(x_data, y_data, fmt="{:.5f}", offset=ANNOT_OFFSET, color="black"):
    """
    Annotate each data point on the current axes with its y value.

    Args:
        x_data : iterable of x values
        y_data : iterable of y values
        fmt    : format string for the y value label
        offset : vertical offset in points above the marker
        color  : text color for annotation
    """
    ax = plt.gca()
    for x, y in zip(x_data, y_data):
        ax.annotate(
            fmt.format(y),
            xy=(x, y),
            xytext=(0, offset),
            textcoords="offset points",
            fontsize=9,
            ha='center',
            color=color
        )


# ── 1. Write Latency ───────────────────────────────────────────────────────────
# Error bars show ± 1 standard deviation across repeated runs at each workload.

plt.figure()

plt.errorbar(df["workload"], df["t_latency"], yerr=df_std["t_latency"],
             marker='o', markersize=MARKER_SIZE, capsize=4, elinewidth=1.2,
             color=COLOR_TRADITIONAL, label="Traditional")
annotate_points(df["workload"], df["t_latency"],
                fmt="{:.5f}", color=COLOR_TRADITIONAL)

plt.errorbar(df["workload"], df["b_latency"], yerr=df_std["b_latency"],
             marker='o', markersize=MARKER_SIZE, capsize=4, elinewidth=1.2,
             color=COLOR_BLOCKCHAIN, label="Blockchain")
annotate_points(df["workload"], df["b_latency"],
                fmt="{:.5f}", color=COLOR_BLOCKCHAIN)

plt.xscale("log")
plt.yscale("log")
plt.xticks(X_TICKS, X_LABELS)

plt.xlabel("Workload (log entries)")
plt.ylabel("Average Write Latency (seconds)")
plt.title("Write Latency vs. Workload")
plt.legend()
plt.grid(True, **GRID_STYLE)
plt.tight_layout()

plt.savefig("latency.png", dpi=600)
plt.show()
print("Saved: latency.png")


# ── 2. Throughput ──────────────────────────────────────────────────────────────
# Error bars show ± 1 standard deviation across repeated runs at each workload.

plt.figure()

plt.errorbar(df["workload"], df["t_throughput"], yerr=df_std["t_throughput"],
             marker='o', markersize=MARKER_SIZE, capsize=4, elinewidth=1.2,
             color=COLOR_TRADITIONAL, label="Traditional")
annotate_points(df["workload"], df["t_throughput"],
                fmt="{:.0f}", color=COLOR_TRADITIONAL)

plt.errorbar(df["workload"], df["b_throughput"], yerr=df_std["b_throughput"],
             marker='o', markersize=MARKER_SIZE, capsize=4, elinewidth=1.2,
             color=COLOR_BLOCKCHAIN, label="Blockchain")
annotate_points(df["workload"], df["b_throughput"],
                fmt="{:.1f}", color=COLOR_BLOCKCHAIN)

plt.xscale("log")
plt.yscale("log")
plt.xticks(X_TICKS, X_LABELS)

plt.xlabel("Workload (log entries)")
plt.ylabel("Throughput (logs/sec)")
plt.title("Throughput vs. Workload")
plt.legend()
plt.grid(True, **GRID_STYLE)
plt.tight_layout()

plt.savefig("throughput.png", dpi=600)
plt.show()
print("Saved: throughput.png")


# ── 3. Estimated Cost ──────────────────────────────────────────────────────────
# Linear y-scale intentional: shows cost explosion clearly at scale.
# No error bars: cost is a deterministic function of measured gas consumption
# and the fixed pricing assumptions in Section IV.B, not an independently
# varying measured quantity, so a standard deviation is not applicable here.

plt.figure()

plt.plot(df["workload"], df["cost_usd"],
         marker='o', markersize=MARKER_SIZE,
         color=COLOR_BLOCKCHAIN, label="Blockchain")
annotate_points(df["workload"], df["cost_usd"],
                fmt="${:,.2f}", color=COLOR_BLOCKCHAIN)

plt.xscale("log")
plt.xticks(X_TICKS, X_LABELS)

plt.text(
    0.97, 0.05,
    f"Gas Price: {GAS_PRICE_GWEI} Gwei\nETH Price: ${ETH_PRICE_USD:,} USD\n(theoretical estimate, not measured)",
    transform=plt.gca().transAxes,
    fontsize=9,
    verticalalignment='bottom',
    horizontalalignment='right',
    bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7)
)

plt.xlabel("Workload (log entries)")
plt.ylabel("Average Estimated Transaction Cost (USD)")
plt.title("Average Estimated Ethereum Transaction Cost vs. Workload")
plt.legend()
plt.grid(True, **GRID_STYLE)
plt.tight_layout()

plt.savefig("cost.png", dpi=600)
plt.show()
print("Saved: cost.png")


# ── 4. Verification Time ───────────────────────────────────────────────────────
# Error bars show ± 1 standard deviation across repeated runs at each workload.

plt.figure()

plt.errorbar(df["workload"], df["verification_time"], yerr=df_std["verification_time"],
             marker='o', markersize=MARKER_SIZE, capsize=4, elinewidth=1.2,
             color=COLOR_BLOCKCHAIN, label="Blockchain")
annotate_points(df["workload"], df["verification_time"],
                fmt="{:.5f}", color=COLOR_BLOCKCHAIN)

plt.xscale("log")
plt.yscale("log")
plt.xticks(X_TICKS, X_LABELS)

plt.xlabel("Workload (log entries)")
plt.ylabel("Verification Time (seconds)")
plt.title("Verification Time vs. Workload (Blockchain Logging)")
plt.legend()
plt.grid(True, **GRID_STYLE)
plt.tight_layout()

plt.savefig("verification.png", dpi=600)
plt.show()
print("Saved: verification.png")


# ── Done ───────────────────────────────────────────────────────────────────────

print("\nAll graphs saved: latency.png | throughput.png | cost.png | verification.png")