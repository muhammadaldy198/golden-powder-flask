# SPDX-License-Identifier: MIT
import os

# Golden Dusting Powder: scented powder class. One 50g shaker
# bottle: 40g cornstarch + 8.5g kaolin + 1.5g fragrance (3%).
RECIPE = (
    "Golden Dusting Powder, a J'adore-inspired scented body powder "
    "for one 50g shaker bottle: whisk 40g cornstarch with 8.5g "
    "kaolin clay in a dry bowl, then drizzle in 1.5g fragrance oils "
    "(3%, 30 drops) base first: musk 3, vanilla 3, cedar 1, "
    "blackberry 1; then heart: jasmine 3, lily-of-the-valley 1, "
    "tuberose 1, freesia 1, rose 3, orchid 1, plum 1, violet 1; "
    "then top last: pear 3, melon 1, magnolia 1, peach 1, mandarin "
    "1, bergamot 1. Rub the oils in with a spoon until no clumps "
    "remain, sieve twice, funnel into the bottle. Seal cool and "
    "dark 7 days, shaking daily; sniff-test day 3, sieve again if "
    "it clumps. Dust shoulders, back and legs after a shower with a "
    "powder puff: pear sparkles, jasmine-rose blooms soft, "
    "musk-vanilla-cedar lingers 3-4 hours. Patch test a pinch on "
    "your inner forearm, wait 24 hours, skip broken skin, wash off "
    "if it itches or reddens, avoid breathing the dust."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
