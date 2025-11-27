from curvpix.bdfparser import Font, Glyph, Bitmap

in_word = "Kikoo Lol"

font = Font("./tkw-font-7-n.bdf")

for ch in in_word:
    glyph = font.glyph(ch)
    if glyph is None:
        continue
    bitmap = glyph.draw()
    for pixel_line in bitmap.bindata:
        for pixel in pixel_line:
            print(pixel)
