from curvpix.bdfparser import Font, Glyph, Bitmap

in_word = "Kikoo Lol"

font = Font("./tkw-font-7-n.bdf")

for ch in in_word:
    gl = font.glyph(ch)
    print(gl)
