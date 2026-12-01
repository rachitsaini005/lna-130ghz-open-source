#!/usr/bin/env python3
"""
spiral_geometry.py -- shared sizing + geometry generator for single-turn square-loop
on-chip inductors.

Sizing uses the modified-Wheeler / "Mohan" expression for planar spiral inductance:

    Mohan, Hershenson, Boyd, Lee, "Simple Accurate Expressions for Planar Spiral
    Inductances," IEEE J. Solid-State Circuits, vol. 34, no. 10, Oct. 1999.

    L = K1 * mu0 * n^2 * d_avg / (1 + K2 * rho)
    d_avg = (d_out + d_in) / 2
    rho   = (d_out - d_in) / (d_out + d_in)
    Square-coil coefficients: K1 = 2.34, K2 = 2.75

For a SINGLE turn (n=1) of trace width w:  d_in ~= d_out - 2*w

Geometry: the loop is built as 4 straight rectangular bars (top/left/right/bottom-*)
forming a square ring, with a small gap in the bottom bar. Two short feed leads
extend outward (in -y) from the gap so ports sit clear of the loop's own near field.

Used identically by klayout_gds.py (layout) and openems_sim.py (EM sim) in this
folder so both stay geometrically consistent.

All lengths in micrometers unless noted.
"""

import numpy as np

MU0 = 4 * np.pi * 1e-7  # H/m
K1, K2 = 2.34, 2.75      # square-coil Mohan coefficients


def mohan_L(d_out_um, w_um, n=1):
    """Inductance (Henries) of an n-turn square spiral, Mohan et al. 1999."""
    d_out = d_out_um * 1e-6
    w = w_um * 1e-6
    d_in = d_out - 2 * n * w
    if d_in <= 0:
        return np.inf
    d_avg = (d_out + d_in) / 2
    rho = (d_out - d_in) / (d_out + d_in)
    return K1 * MU0 * n**2 * d_avg / (1 + K2 * rho)


def solve_dout_for_L(L_target_H, w_um, n=1, d_lo=10.0, d_hi=2000.0, tol=1e-16, max_iter=200):
    """Bisection solve for outer dimension d_out (um) hitting L_target_H (Henries)."""
    lo, hi = d_lo, d_hi
    f_lo = mohan_L(lo, w_um, n) - L_target_H
    f_hi = mohan_L(hi, w_um, n) - L_target_H
    if f_lo * f_hi > 0:
        raise ValueError(
            f"Target L={L_target_H*1e12:.1f} pH not bracketed in d_out in [{d_lo},{d_hi}] um "
            f"for w={w_um} um, n={n} -- widen the search range or change w/n."
        )
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        f_mid = mohan_L(mid, w_um, n) - L_target_H
        if abs(f_mid) < tol:
            break
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return mid


def square_loop_segments(d_out, w, gap, port_length):
    """
    Build a single-turn square loop with a gap in the bottom side and two feed
    leads extending downward (-y) from the gap edges.

    Returns a list of dicts, each: {'name': str, 'start': (x0, y0), 'stop': (x1, y1)}
    describing axis-aligned rectangles (footprint only -- extrude in z separately).
    All coordinates in the same units as d_out/w/gap/port_length (um recommended),
    centered on the origin.
    """
    half_out = d_out / 2.0
    half_in = half_out - w  # inner edge of the ring trace

    segs = []

    # Top bar: full width
    segs.append({'name': 'top',
                 'start': (-half_out, half_in),
                 'stop': (half_out, half_out)})

    # Left bar: full height
    segs.append({'name': 'left',
                 'start': (-half_out, -half_out),
                 'stop': (-half_in, half_out)})

    # Right bar: full height
    segs.append({'name': 'right',
                 'start': (half_in, -half_out),
                 'stop': (half_out, half_out)})

    # Bottom-left bar (up to the gap)
    segs.append({'name': 'bottom_left',
                 'start': (-half_out, -half_out),
                 'stop': (-gap / 2.0, -half_in)})

    # Bottom-right bar (from the gap)
    segs.append({'name': 'bottom_right',
                 'start': (gap / 2.0, -half_out),
                 'stop': (half_out, -half_in)})

    # Feed lead 1 (port 1), extends down from bottom-left gap edge
    segs.append({'name': 'feed1',
                 'start': (-gap / 2.0 - w, -half_out - port_length),
                 'stop': (-gap / 2.0, -half_out)})

    # Feed lead 2 (port 2), extends down from bottom-right gap edge
    segs.append({'name': 'feed2',
                 'start': (gap / 2.0, -half_out - port_length),
                 'stop': (gap / 2.0 + w, -half_out)})

    return segs


if __name__ == '__main__':
    w = 4.0
    gap = 6.0
    for name, L_pH in [('L1', 40), ('L2', 100), ('L4', 107)]:
        L_target = L_pH * 1e-12
        d_out = solve_dout_for_L(L_target, w, n=1)
        L_check = mohan_L(d_out, w, n=1)
        print(f"{name}: target={L_pH} pH  ->  d_out={d_out:.2f} um  "
              f"(Mohan check: {L_check*1e12:.2f} pH), w={w} um, single turn")
