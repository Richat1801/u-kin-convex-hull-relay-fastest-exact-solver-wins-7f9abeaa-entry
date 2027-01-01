# Convex Hull Relay entry

Entry for the make.fun bounty
[Convex Hull Relay: Fastest Exact Solver Wins](https://make.fun/bounty/u-kin-convex-hull-relay-fastest-exact-solver-wins-7f9abeaa).

![bounty](https://make.fun/badge/u-kin-convex-hull-relay-fastest-exact-solver-wins-7f9abeaa.svg)
![rank](https://make.fun/badge/u-kin-convex-hull-relay-fastest-exact-solver-wins-7f9abeaa/Richat1801/u-kin-convex-hull-relay-fastest-exact-solver-wins-7f9abeaa-entry/rank.svg)
![reward](https://make.fun/badge/u-kin-convex-hull-relay-fastest-exact-solver-wins-7f9abeaa/Richat1801/u-kin-convex-hull-relay-fastest-exact-solver-wins-7f9abeaa-entry/reward.svg)

`main.py` (Python 3.13, standard library only) reads the test file from
the input directory and writes one `H A` line per point set: the number
of extreme convex-hull corners and twice the hull area.

Approach: parse all integers in one C-accelerated pass, pack each point
into a single integer key so one sort orders the points, then run a
simultaneous lower/upper monotone chain with exact integer cross
products and cached stack tops. The shoelace sum over the joined chains
gives twice the area.
