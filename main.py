"""One Line: Your Wi-Fi Router Finally Confesses.

Gate: /output/entry.txt, UTF-8, 1-280 characters, one line.
Judge brief (from kit): one sentence you get in two seconds; specific and
absurd beats generic; the grudge only a router that survived your movie
nights would hold, delivered deadpan; short is strong.

Eight candidates, hand-scored on scene / voice / twist (each /5):
1. "I don't die every night, I clock out, because the only time anyone
   touches me is to unplug me and count to ten like I'm the problem."
   scene 5 (unplug-and-count-to-ten is the universal router ritual),
   voice 5 (deadpan employee), twist 4 (death -> quitting). Total 14.
2. "Every night at 11:47 I cut out on purpose, because that's when you
   say 'one more episode' to a router that hasn't slept since 2019."
   scene 4, voice 4, twist 3 (specific time is nice, punchline softer). 11.
3. "I'm not broken; I just refuse to stream another episode for people
   who call me 'the internet' and blame me for the weather."
   scene 3, voice 4, twist 3. 10.
4. "You named the network 'PrettyFlyForAWifi' and then wonder why I have
   commitment issues."
   scene 3, voice 3, twist 2 (name joke is well-worn). 8.
5. "I die during your video calls because your boss has heard enough of
   your 'sorry, you're breaking up' and honestly so have I."
   scene 4, voice 3, twist 3. 10.
6. "Six years I have blinked in this corner, and the only compliment I
   ever got was 'oh good, it's back.'"
   scene 4 (blinking corner light), voice 4, twist 3. 11.
7. "I hold your signal hostage until someone in this house finally asks
   how I'm doing."
   scene 2, voice 4, twist 3 (hostage framing, less concrete). 9.
8. "The microwave and I have an agreement: it gets the kitchen, I get
   blamed for everything, and at midnight I collect."
   scene 3, voice 3, twist 3 (microwave interference is a known bit). 9.

Winner: candidate 1. The count-to-ten detail is the most specific,
instantly pictured scene, and "clock out" reframes every nightly dropout
as a labor dispute in one beat.
"""

import os

LINE = (
    "I don't die every night \u2014 I clock out, because the only time anyone "
    "touches me is to unplug me and count to ten like I'm the problem."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
