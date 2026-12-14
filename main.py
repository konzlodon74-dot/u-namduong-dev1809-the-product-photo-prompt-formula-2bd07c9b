import os

TEXT = """FORMULA: Studio photo of [PRODUCT: material/color/size/detail], centered 80% frame, [BACKGROUND: seamless white #FFFFFF], [ANGLE: eye-level 15° three-quarter], [LENS: 85mm f/8 ISO100 sharp], [LIGHTING: softbox 45° left, reflector right, top strip], [STYLE: premium catalog photoreal], [SHADOW: soft contact shadow, faint reflection], [COLOR: true-to-life, neutral WB]. Negative: props, hands, text, distorted logo, blur, warped/extra parts.
EXAMPLE: Sage ceramic mug 350ml speckled glaze, centered 80% frame, seamless white #FFFFFF, eye-level 15° three-quarter, 85mm f/8 ISO100 sharp, softbox 45° left, reflector right, top strip, premium catalog photoreal, soft contact shadow, faint reflection, true-to-life neutral WB. Negative: props, hands, text, steam, blur, warped handle."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)

if __name__ == "__main__":
    main()
