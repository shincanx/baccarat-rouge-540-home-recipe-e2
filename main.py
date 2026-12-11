import os
from pathlib import Path

TEXT = (
    "10 ml extrait inspired by Baccarat Rouge 540 — original, mixable at home. "
    "Buy 10% dilutions from a DIY perfumery shop: saffron absolute, jasmine sambac, "
    "fir balsam, oakmoss, ambroxan, ethyl maltol; plus amberwood (Iso E Super-type), "
    "ambergris accord, Atlas cedarwood, perfumer ethanol, DPG. If neat, pre-dilute "
    "strong absolutes 1:9 in DPG. In a 10 ml amber spray bottle add base first: "
    "18 drops ambroxan 10%, 10 cedarwood, 6 fir balsam 10%, 4 oakmoss 10%, "
    "8 ethyl maltol 10% (sugar-cane sweetness). Heart: 22 drops amberwood, "
    "10 ambergris accord. Top last: 14 drops saffron 10%, 16 jasmine 10%. "
    "Fill to 10 ml with ethanol (~7.5 ml), shake 30 seconds. Macerate dark and cool: "
    "shake daily in week 1, rest weeks 2-3, chill 24h and paper-filter if cloudy. "
    "Wear 2 sprays on skin; store upright away from heat/light. "
    "Safety: oakmoss/saffron/jasmine can irritate - patch-test, never exceed these drops."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or str(Path(__file__).parent)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", out_dir), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
