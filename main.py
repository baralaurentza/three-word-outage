import os

# Three-Word Production Outage Alert: exactly three
# words plus a parenthetical, 140 characters maximum.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - The format is the joke: a terse incident alert
#   that cannot stop explaining itself, so the
#   parenthetical had to escalate in stages.
# - "Deploy broke prod" is the three-word confession
#   every engineer fears sending, and it names the
#   culprit instead of hiding behind "an issue".
# - The parenthetical runs again, obviously,
#   spectacularly: recurrence, inevitability, scale,
#   each word worse than the last.
# - "During lunch" is the final, smallest, most
#   personal disaster, which is why it lands last:
#   outages are measured in ruined meals.
# - Cut candidates about Friday deploys: true, but
#   the most crowded angle in any dev-humor field.

LINE = (
    "Deploy broke prod "
    "(again, obviously, spectacularly, and somehow during my lunch)"
)


# Revision: exactly three words before the parenthesis
# verified; "somehow" added because nobody can ever
# explain the timing, and that bafflement is the laugh.
# Second revision 2026-12-17: rechecked live bounty,
# fee $0 and open; three-word count reverified.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
