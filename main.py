"""Scale-proof hand-held studio formula for small product photos.

Structure: one fill-in formula whose every photographic decision is a
labelled slot with a locked default, plus one filled example resolving
every slot. A seller reuses it by swapping only the product slot; the
hand proves true scale while the seamless studio sweep keeps the shot
catalogue-clean. Entry stays under 120 words and the 780 character gate.
"""

import os

FORMULA = (
    "FORMULA (swap only [PRODUCT]): Studio e-commerce photo of "
    "[PRODUCT+colour], held between thumb and forefinger, clean hand "
    "proving true scale, 65% of 4:5 frame; [ANGLE: eye-level, 30-degree "
    "turn]; [LENS: 85mm f/8, sharp label]; [LIGHT: softbox "
    "upper-left, bounce right, rim light]; [BACKGROUND: seamless "
    "off-white, soft shadow]; [STYLE: photorealistic catalogue, true "
    "colour]. Negative: extra fingers, text, watermark, glare, blur, "
    "warped, cropped."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of amber glass serum dropper "
    "bottle, black cap, held between thumb and forefinger, clean hand "
    "proving true scale, 65% of 4:5 frame, eye-level 30-degree turn, 85mm "
    "f/8 sharp label, softbox upper-left, bounce right, rim light, "
    "seamless off-white, soft shadow, photorealistic catalogue, true "
    "colour."
)

ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
