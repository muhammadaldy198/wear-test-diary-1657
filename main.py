"""Black Opium wear-test diary, staged offline 2026-12-21.

Research live 2026-12-21: EDP 15-20%, woody/amber macerate
3-6 weeks, chill-filter. Calibration band 733147-791137,
cap-fill 94%+, cure 28 days. Counting Midnight counts final;
this stages only, no submit before final evidence.
"""

import os

# Separate-turn revision: hour receipts replace QC-card class
# that ranked 4089; diary must match twice.
RECIPE = (
    "Wear-Test Diary: Midnight Coffee Vanilla, one small spray bottle from a 100g whole-gram batch.\n"
    "BASE: vanilla absolute 5g, coffee absolute 2g, patchouli oil 1g, cedarwood oil 1g. HEART: jasmine absolute 3g, orange blossom absolute 3g. TOP: pear fragrance oil 2g, pink pepper oil 1g.\n"
    "Invariant: concentrate exactly 18g plus perfumer's alcohol 82g = 100g, 18% EdP, whole grams only.\n"
    "Dissolve BASE, add HEART then TOP, seal dark, macerate 28 days, swirl weekly. Chill 24 hours, cold-filter, leave sediment.\n"
    "Wear receipt hour 0: pear and pink pepper in 5 minutes. Hour 2: jasmine and orange blossom over coffee. Hour 6: vanilla, patchouli and cedar still on skin; if gone by hour 4, next batch moves 1g pear to vanilla, one slot only. If coffee shouts at hour 2, move 1g coffee to jasmine.\n"
    "Patch test 24 hours; keep from flame, eyes and broken skin; obey supplier limits. Two sprays, diary must match on two evenings before gifting."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
