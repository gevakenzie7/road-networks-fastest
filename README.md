# 32 Road Networks — Fastest Python Shortest Paths

Entry for the make.fun bounty [32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) ($2, top 3 paid, free entry).

[![make.fun bounty](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/gevakenzie7/road-networks-fastest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/gevakenzie7/road-networks-fastest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

`main.py` reads every map from `/input/<id>.in` and writes, per map, the reachable-node count and the sum of shortest distances from all hubs to `/output/<id>.out`. All numbers are parsed in one pass, roads are counting-sorted by start node into one flat packed list (`target << 20 | weight`, self-loops dropped), and a single multi-source Dijkstra runs with heap entries packed as one integer (`distance << 13 | node`), skipping settled targets and stopping once every node is settled.

Local checks: all 3 public examples match byte-for-byte (practice 20 maps in ~82 ms), 300 random maps match a Bellman-Ford brute force with 0 mismatches, a largest-size map (5,000 nodes / 25,000 roads / 10 hubs) solves in ~35 ms and 32 maps totalling 80,000 roads in ~115 ms, against the 0.75 s per-case cap.
