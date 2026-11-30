"""PARAMETERS — Diptyque discovery-set stand, "le jardin". Every dimension lives here; model.py has no literals.

A thin plate bent into an arc with a pond along its front, and every bottle standing ON its own
pedestal, in a shallow recess that only locates it. The pedestals rise in steps toward the centre
(STEP_RISE per level), so the bottles themselves are raised, not just the walls round them. Each
kind of bottle keeps to its own group:
  * the two ENDS of the front arc: the 1.5 ml testers, TESTERS_PER_SIDE a side, on the lowest
    round pedestals (levels 0, 1 from the outside in);
  * the middle of the front arc: the five 2 x 4 cm cuboids on rectangular pedestals (levels 2-4,
    highest in the centre);
  * the back row: the five 12 cm cylinders on fluted columns (Bois Corse / Tam Dao wood, Diptyque's
    fluted glass), levels 3-5, the crown in the centre highest of all;
  * the POND in front (Lunamaris moon, Lilyphea lily pads and water lily, L'Ombre dans l'Eau
    ripples, a Philosykos fig leaf afloat) and a rose petal behind every column (Rose Roche).

Coordinates: the arc centre is the origin, the stand is symmetric about +Y and the viewer looks
from the -Y side (from the centre outward), +Z up, bed at z=0. Angles are from +Y, counter-clockwise
positive, so a positive angle is on the viewer's LEFT. The arc's ends wrap past 90 deg toward the
viewer, which is where the testers sit; past 90 deg the plate gets no wider.
"""
from math import asin, atan, cos, degrees, hypot, pi, radians, sin

# --- the bottles (measured by the user, 2026-10-06) -------------------------------------
CUBE_W = 40.0           # mm, cuboid width along the row (the wide face, toward the viewer)
CUBE_D = 20.0           # mm, cuboid depth front to back
CUBE_H = 50.0           # mm, cuboid height including the cap
CUBE_CORNER_R = 2.0     # mm, the glass cuboid's vertical-edge radius (ASSUMED; a sharp corner still fits)
CYL_CIRC = 60.0         # mm, cylinder circumference
CYL_D = round(CYL_CIRC / pi, 2)    # mm, cylinder diameter: 19.1
CYL_H = 120.0           # mm, cylinder height including the cap
TEST_CIRC = 40.0        # mm, 1.5 ml tester vial circumference
TEST_D = round(TEST_CIRC / pi, 2)  # mm, tester diameter: 12.73
TEST_H = 60.0           # mm, tester height including the cap
BOTTLES_PER_ROW = 5     # count, cuboids and cylinders: each set is five bottles
TESTERS_PER_SIDE = 2    # count, testers at each end of the front arc (3 still fits the bed)

# --- recesses: shallow, they locate the bottle, the pedestal does the raising -----
CLEARANCE = 1.6         # mm, added to the cuboid's width and depth and to each round bottle's diameter
                        #     (0.8 a side): fits a tape measurement ~0.5 mm over, and keeps the play small
                        #     enough that a recess's rim catches a tall bottle before it can tip over
CUBE_RECESS = 6.0       # mm, a 20 x 40 base stands on its own; the recess only keeps it in place
CYL_RECESS = 12.0       # mm, 120 x 19 mm: with 1.6 mm play the rim stops it at ~8 deg, inside the ~9 deg
                        #     at which it would tip (centre of mass at most half its height)
TEST_RECESS = 8.0       # mm, 60 x 12.7 mm: stopped at ~11 deg, it tips at ~12
LEAD_IN = 1.2           # mm, 45 deg chamfer at each rim so a bottle finds its recess
WEB = 4.0               # mm, wall between neighbouring cuboid recesses (10 perimeters)
FLOOR_T = 2.4           # mm, solid under the lowest recess
POCKET_R_FRAC = 0.9     # ratio, pocket_array's corner clamp (corner <= 0.9 x half the short side);
                        #     repeated here so the pedestals and fit-check envelopes match the recesses
CUBE_POCKET = (CUBE_W, CUBE_D, CUBE_RECESS)            # mm, pocket_array (x, y, depth)

# --- pedestals ------------------------------------------------------------------
# Each recess is ringed by its pedestal: the recess's lead-in outline grown by PLINTH_RIM. The
# cylinders' columns are fluted, so they are FLUTE_R wider to keep the rim whole between flutes.
PLINTH_RIM = 1.6        # mm, band of pedestal top showing round each lead-in (4 lines)
PLINTH_GAP = 2.4        # mm, minimum gap between neighbouring pedestals / columns
PLINTH_CHAMFER = 0.4    # mm, chamfer on each pedestal's top edge
FLUTE_R = 1.2           # mm, column flute radius = depth
FLUTE_PITCH = 4.0       # mm, flute spacing round a column (lands of 1.6 mm between flutes)
FLUTE_OVERSHOOT = 1.0   # mm, flutes run past the column top so they open cleanly through it
EMBED = 0.2             # mm, raised features (pedestals, pads, moon) start this far below their surface so they fuse
OVERSHOOT = 0.5         # mm, cutters start this far outside the face they cut, so no faces coincide

_CUBE_PW, _CUBE_PD = CUBE_W + CLEARANCE, CUBE_D + CLEARANCE    # mm, cuboid recess footprint (along, radial)
_GROW = LEAD_IN + PLINTH_RIM
CUBE_PLINTH = (_CUBE_PW + 2 * _GROW, _CUBE_PD + 2 * _GROW,
               min(CUBE_CORNER_R, _CUBE_PD / 2 * POCKET_R_FRAC) + _GROW)   # mm, (along, radial, corner r)
CYL_COLUMN_R = (CYL_D + CLEARANCE) / 2 + _GROW + FLUTE_R       # mm, fluted column radius
TEST_TOWER_R = (TEST_D + CLEARANCE) / 2 + _GROW                # mm, tester pedestal radius
_N_FLUTES = round(2 * pi * CYL_COLUMN_R / FLUTE_PITCH)        # count, flutes round a column
FLUTE_ARC_DEG = 360 * (_N_FLUTES - 0.5) / _N_FLUTES           # deg, arc_flutes span giving _N_FLUTES evenly round
COLUMN_FLUTE_PITCH = 2 * pi * CYL_COLUMN_R / _N_FLUTES        # mm, FLUTE_PITCH adjusted to close the circle

# --- levels -----------------------------------------------------------------------
# Pedestal top = PEDESTAL_BASE + level x STEP_RISE. Along the front arc the level counts positions
# in from the end (testers 0, 1, then cuboids 2, 3, 4 at the centre); the back row starts one level
# above the end cuboids and rises to the crown (3, 4, 5).
PLATE_T = 7.0           # mm, the plate everything stands on (the shore)
POND_TOP = 4.0          # mm, the water surface along the front
STEP_RISE = 6.0         # mm, per level
PEDESTAL_BASE = PLATE_T + STEP_RISE                    # mm, the outer testers' pedestal top: one step up off the plate
CYL_LEVEL0 = TESTERS_PER_SIDE + 1                      # level of the back row's end cylinders
if PEDESTAL_BASE - max(TEST_RECESS, CUBE_RECESS) < FLOOR_T:
    raise ValueError("a recess would break through the bed: raise PEDESTAL_BASE")

# --- the arc -----------------------------------------------------------------
ARC_R = 110.0           # mm, radius of the front arc's recess centres (cuboids and testers)
CYL_PITCH = 34.0        # mm, centre to centre of the cylinder columns (>= 2 columns' radius + PLINTH_GAP)
FRONT_LIP = 6.0         # mm, cuboid recess to the plate's front edge (the shore)
END_WALL = 4.0          # mm, flat past the outermost pedestal, at each end and behind the front arc
BACK_WALL = 3.0         # mm, column to the start of the back edge's fillet
EDGE_R = 2.5            # mm, fillet on the plate's top edge
CORNER_R = 4.0          # mm, plan-view radius on the plate's corners
BED_CHAMFER = 0.4       # mm, elephant-foot chamfer round the bed edge
TIER_OVERLAP = 1.0      # mm, how far one plan runs under the next, past its corner radius, so hidden corners stay buried

R_IN = ARC_R - _CUBE_PD / 2 - FRONT_LIP                # mm, the shore: the plate's front edge
_CUBE_BACK = ARC_R + CUBE_PLINTH[1] / 2                # mm, cuboid pedestals' back face
R_FRONT_OUT = _CUBE_BACK + END_WALL + EDGE_R           # mm, the plate's back edge along the front arc
R_CYL = _CUBE_BACK + PLINTH_GAP + CYL_COLUMN_R         # mm, cylinder columns' centres
R_OUT = R_CYL + CYL_COLUMN_R + BACK_WALL + EDGE_R      # mm, back edge between the petals
if ARC_R - CUBE_PLINTH[1] / 2 < R_IN + EDGE_R:
    raise ValueError("a pedestal overhangs the shore: raise FRONT_LIP or shrink PLINTH_RIM")
if CYL_PITCH < 2 * CYL_COLUMN_R + PLINTH_GAP:
    raise ValueError("CYL_PITCH leaves less than PLINTH_GAP between columns")


def _pitch_for(width: float, radius: float) -> float:
    """deg between centres for a chord of ``width`` at ``radius``."""
    return degrees(2 * asin(width / 2 / radius))


def _half_deg(half_w: float, r_inner: float) -> float:
    """deg from a rectangle's centre line to its inner corner, the rectangle facing the arc centre."""
    return degrees(atan(half_w / r_inner))


def _gap_to_pedestal(r: float, a: float, radius: float) -> float:
    """mm from a disc of ``radius`` at (r, a deg) to a cuboid pedestal at angle 0 (rounded corners ignored)."""
    x, y = abs(r * sin(radians(a))), r * cos(radians(a)) - ARC_R
    dx, dy = max(x - CUBE_PLINTH[0] / 2, 0.0), max(abs(y) - CUBE_PLINTH[1] / 2, 0.0)
    return hypot(dx, dy) - radius


# Cuboid pitch: WEB between recesses at their crowded inner edge, and PLINTH_GAP between pedestals at
# their inner corners (rectangles on an arc converge toward the centre).
_CUBE_IN = ARC_R - CUBE_PLINTH[1] / 2                  # mm, pedestals' inner face
FRONT_PITCH_DEG = round(max(
    _pitch_for(_CUBE_PW + WEB, ARC_R - _CUBE_PD / 2 - LEAD_IN),
    2 * _half_deg(CUBE_PLINTH[0] / 2, _CUBE_IN) + degrees(PLINTH_GAP / _CUBE_IN)), 2)
CUBE_HALF_DEG = (BOTTLES_PER_ROW - 1) / 2 * FRONT_PITCH_DEG    # deg, outermost cuboid centre

# Testers: the first one clear of the end cuboid's pedestal by PLINTH_GAP, the rest at their own pitch.
_lo, _hi = 0.0, 90.0
for _ in range(60):                                    # bisect the angle past the end cuboid
    _mid = (_lo + _hi) / 2
    _lo, _hi = (_lo, _mid) if _gap_to_pedestal(ARC_R, _mid, TEST_TOWER_R) >= PLINTH_GAP else (_mid, _hi)
TEST_PITCH_DEG = round(_pitch_for(2 * TEST_TOWER_R + PLINTH_GAP, ARC_R), 2)
TEST_ANGLES = tuple(round(CUBE_HALF_DEG + _hi, 2) + i * TEST_PITCH_DEG for i in range(TESTERS_PER_SIDE))  # deg, left side
PLATE_SECTOR_DEG = round(2 * (TEST_ANGLES[-1] + degrees(asin(TEST_TOWER_R / ARC_R) + END_WALL / R_IN)), 2)  # deg

CYL_PITCH_DEG = round(_pitch_for(CYL_PITCH, R_CYL), 2)
CYL_HALF_DEG = (BOTTLES_PER_ROW - 1) / 2 * CYL_PITCH_DEG       # deg, outermost cylinder centre

# --- the back edge: rose petals ----------------------------------------------
# One petal behind each column, all one size, overlapping so the notch between two sits PETAL_NOTCH
# outside R_OUT: the band's plain arc never shows between petals (where it did as a sub-mm flat,
# the top fillet failed on it).
PETAL_REACH = 10.0      # mm, how far each petal's tip stands proud of R_OUT
PETAL_NOTCH = 1.0       # mm, the notch between two petals sits this far outside R_OUT
PETAL_SMOOTH = 4.0      # mm, radius in the notch between petals, and where the back meets the front arc
# Petal radius from tip radius T, notch radius N and half the pitch: the notch is where neighbouring
# circles of radius r, centred at T - r, cross on the bisector.
_T, _N = R_OUT + PETAL_REACH, R_OUT + PETAL_NOTCH
_K = cos(radians(CYL_PITCH_DEG / 2))
PETAL_R = round((_N ** 2 + _T ** 2 - 2 * _N * _K * _T) / (2 * (_T - _N * _K)), 2)   # mm
R_PETAL = _T - PETAL_R                                 # mm, petal centres
BACK_SECTOR_DEG = round(2 * (CYL_HALF_DEG + max(
    degrees(asin(CYL_COLUMN_R / R_CYL) + (END_WALL + CORNER_R) / R_CYL),
    degrees(asin(PETAL_R / R_PETAL) + (CORNER_R + PETAL_SMOOTH) / R_OUT))), 2)   # deg, the back band

# --- the pond: water, moon, lilies and a fig leaf ----------------------------------
POND_W = 22.0           # mm, mean radial width of the pond in front of the shore
POND_WAVE = 1.6         # mm, amplitude of the wavy water's edge
POND_WAVES = 8          # count, waves along the water's edge (it now runs the whole arc, testers too)
POND_CORNER_R = 8.0     # mm, plan radius on the pond's end corners
POND_EDGE_R = 1.5       # mm, fillet on the pond's top edge
R_POND = R_IN - POND_W                                 # mm, mean radius of the water's edge
R_POND_MID = (R_POND + R_IN) / 2                       # mm, where pond features are laid out

# Lily pads: (angle deg, radial offset from R_POND_MID mm, radius mm, slit direction deg).
# Pad 0 carries the water lily; it sits in front of the second cuboid on the viewer's left.
# A ripple ring must CROSS the shore's clip circle (R_IN - RIPPLE_MARGIN) or stay clear of it: at
# dr 0.5 pad 0's first ring touched it at one point, which left a non-manifold edge in the mesh.
# Both rippled pads sit so their first ring tops out ~0.7 mm inside it and the second ~0.9 outside.
LILY_PADS = ((FRONT_PITCH_DEG, -1.0, 7.5, 200.0),
             (FRONT_PITCH_DEG * 1.55, -3.0, 4.5, 120.0),
             (-FRONT_PITCH_DEG * 1.5, 0.5, 6.0, 330.0),
             (-FRONT_PITCH_DEG * 2.05, -2.5, 4.0, 60.0))
LILY_H = 1.2            # mm, pad height above the water
                        #     Plain pads, no vein grooves: at these sizes the veins read as clock ticks
LILY_FLOWER_PAD = 0     # index into LILY_PADS
LILY_FLOWER_R = (4.4, 2.7)     # mm, outer and inner petal ring radius (two stacked rosettes)
LILY_FLOWER_PETALS = 8  # count, per ring; the inner ring turns half a petal
LILY_FLOWER_LAYER = 1.2  # mm, each ring stands this much above the one below (the first above the pad)

# The moon on the water, centre front: (angle deg, radial offset mm, radius mm, rotation deg)
MOON = (0.0, 0.0, 6.5, 120.0)
MOON_H = 0.8            # mm, relief height above the water

# The fig leaf floating at the pond's left end, in front of the testers (Philosykos):
# (angle deg, radial offset mm, length mm, rotation deg). A plain silhouette, no veins: five veins
# meeting at a hub read as a maple leaf.
FIG = (TEST_ANGLES[0], 0.0, 12.0, 75.0)
FIG_H = 0.8             # mm, relief height above the water

# Ripples spreading from the pads (L'Ombre dans l'Eau): rings around these pads, clipped to the water.
RIPPLE_PADS = (0, 2)    # indices into LILY_PADS
RIPPLE_FIRST = 2.2      # mm, first ring's distance outside the pad edge
RIPPLE_PITCH = 2.4      # mm, ring spacing
RIPPLE_COUNT = 3        # count
RIPPLE_W = 0.8          # mm, ring groove width
RIPPLE_D = 0.6          # mm, ring groove depth
RIPPLE_MARGIN = 1.2     # mm, rings stop this far inside the pond's edge, off the fillet and the shore
RIPPLE_MIN_AREA = 8.0   # mm2, ring fragments smaller than this (stubs left where a ring is clipped by a
                        #     pad or the shore) are dropped: they print as specks, and two side by side
                        #     left the tessellation open

# --- feet --------------------------------------------------------------------
PAD_D = 10.0            # mm, stick-on rubber / felt dots (optional; recesses locate them)
PAD_DEPTH = 0.8         # mm, recess depth
PAD_INSET = 14.0        # mm, pad centre distance from the plate's inner/outer edge and its ends
