"""Name the Final Boss - entry program.

Writes exactly one boss name, and nothing else, to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 60 characters; the judge wants one
original name of one to three words that sounds epic spoken aloud, is
memorable days later, fits a last encounter, and feels fresh rather
than assembled from stock fantasy or sci-fi parts.

Drafting notes (candidates considered and revised in this session):

Round one, broad sweep:
  Voidmother        - "void" is stock filler; a familiar blend.
  Oblivion King     - generic title, stock king-plus-abstract pairing.
  The Last God      - clean scale and very memorable, but low freshness;
                      reads like a description many entrants could reach.
  Godgrave          - hard consonants, a grave big enough for gods, but
                      it can read as a place instead of a being.
  Nightreaver       - stock night- / -reaver fantasy machinery.
  Threnos           - obscure; spelling and pronunciation friction.
  Vesperion         - elegant, but the threat is too soft.
  The Hollow Crown  - strong image, yet a crown is an object, not a boss.
  Endmother         - fresh maternal dread, but "end" is blunt and the
                      word feels clipped in the mouth.
  The Ninth Grave   - clever numbered mystery, but again a place/object,
                      and nine graves is a smaller scale than a final boss.
  Dreadmother       - an emotion, less concrete and visual than a grave.
  Womb of Graves    - vivid horror, but narrower and more disgust than epic.
  Malachar, Vharok, Thanavex - invented or blended syllables; Thanavex is
                      a thana-plus-vex sci-fi blend, the others are easy
                      to forget and hard to spell after one hearing.

Round two, head to head on the judge's criteria, in order:
  Gravemother beats Godgrave and The Ninth Grave because she is clearly
  a being, not a location. She beats The Last God on freshness: a mother
  whose offspring are graves is an image a player repeats days later,
  while "last god" is a plain summary of scale. She beats Mother of Ends
  (the three-word expansion tried next) because that version explains
  itself more and loses the punch of a single true name.

Round three, micro-revisions:
  "Grave Mother" as two words reads like a job description, so the two
  halves were fused into one word: a name, not a label.
  "The Gravemother" was tried and the article was cut; length for its
  own sake does not count, and the bare name lands harder.
  "Gravemother Eternal" was tried and cut for the same reason: "eternal"
  is stock epic padding.
  "Saint Gravemother" was tried last; the saint adds irony but dilutes
  the threat and narrows her to religious settings, so it was dropped.

Final name: Gravemother
  One word, eleven characters. The opening GR is a hard attack when spoken,
  the V gives the middle grit, and it ends low and slow on "mother".
  She does not fill one grave; she is the source of all of them, which
  hints at scale, power and menace without explaining anything.
"""

from pathlib import Path

NAME = "Gravemother"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
