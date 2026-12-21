from pathlib import Path

RECIPE_MATERIALS = "\n".join(
    (
        "GOOD GIRL, INSPIRED (kitchen perfumery, beginner). Not affiliated; from the publicly known notes: tuberose, jasmine, tonka, cacao, almond, coffee.",
        "You need: 30ml glass spray bottle, perfumer's alcohol (or 190-proof grain alcohol), small scale, coffee filters.",
        "Concentrate, 6g: tuberose absolute 1.5g, jasmine absolute 1.2g, tonka bean absolute 1.2g, cacao absolute 0.9g, bitter almond oil 0.3g (use sparingly), coffee CO2 extract 0.6g, sandalwood oil 0.3g.",
    )
)

RECIPE_PROCEDURE = "\n".join(
    (
        "Steps: 1) Weigh concentrate into the bottle, warming absolutes in warm water so they pour. 2) Add 24g alcohol (20% strength). 3) Shake gently, cap, label with the date. 4) Macerate 4 weeks in a dark cupboard, shaking every few days; florals bloom first, tonka and cacao settle under. 5) Chill overnight, filter if cloudy, rest 48h.",
        "Safety: patch-test on the inner elbow for 24h; never exceed the almond amount; keep off broken skin, away from flame; stop if irritation occurs. Personal use only.",
    )
)

ENTRY = "\n".join((RECIPE_MATERIALS, RECIPE_PROCEDURE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
