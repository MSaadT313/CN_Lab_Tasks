import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("cwnd.dat", ndmin=2)

time = data[:, 0]
cwnd = data[:, 1]

plt.figure(figsize=(14, 7))
plt.plot(time, cwnd, linewidth=1.2, label="TCP NewReno cwnd")

plt.title("TCP NewReno Congestion Window")
plt.xlabel("Time (seconds)")
plt.ylabel("Congestion Window (bytes)")

plt.annotate(
    "Slow Start",
    xy=(2.0, 55000),
    xytext=(1.4, 65000),
    arrowprops=dict(arrowstyle="->")
)

plt.annotate(
    "Congestion response",
    xy=(2.55, 35000),
    xytext=(3.0, 45000),
    arrowprops=dict(arrowstyle="->")
)

plt.annotate(
    "Congestion Avoidance",
    xy=(6.0, 26000),
    xytext=(5.0, 40000),
    arrowprops=dict(arrowstyle="->")
)

plt.annotate(
    "Repeated packet-loss events",
    xy=(12.5, 22000),
    xytext=(13.0, 45000),
    arrowprops=dict(arrowstyle="->")
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("cwnd_annotated.png", dpi=200)
plt.show()
