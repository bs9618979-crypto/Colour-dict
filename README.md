# Wada colors

Live: https://bs9618979-crypto.github.io/Colour-dict/

A browsable app for every color combination in Sanzo Wada's A Dictionary of Color Combinations, Volume 1 and Volume 2: 581 combinations and 193 colors, with day and night themes.

It also has a wardrobe tool. Add photos of your clothes, and the app reads each garment's color, matches it to the closest dictionary color, and suggests outfits from the dictionary's combinations.

## Features

- Browse all combinations, filter by volume, number of colors, season or month, and search by color name or hex code
- Browse all 193 colors and see which combinations use each one
- Save favorites and copy palettes as HEX, CSS or JSON
- Wardrobe: take or choose photos, pick the colors that are clothes, choose a type (Top, Bottom, Dress, Outerwear, Shoes, Accessory)
- Outfit suggestions at three match levels (Exact, Close, Loose), with a filter for complete outfits
- Select and delete wardrobe pictures

## Privacy

Everything runs in the browser. There is no server and nothing is uploaded. Photos and saved items are stored on your device in the browser's IndexedDB and localStorage. The page loads its fonts from Google Fonts.

## Run it

It is a single static page. Open `index.html` in a browser, or serve the folder with any static host. This repository is set up for GitHub Pages.

## Build

`index.html` is generated from the template and the color data:

```
python3 -I src/build.py src/template.html src/data.json index.html
```

## Data

- Volume 1 colors and combinations come from [mattdesl/dictionary-of-colour-combinations](https://github.com/mattdesl/dictionary-of-colour-combinations) (348 combinations).
- Volume 2 colors and combinations come from [wassilyevich/sanzo-color](https://github.com/wassilyevich/sanzo-color) (233 combinations: 72 seasonal and 161 design combinations).
- Colors are stored as CMYK and converted to screen RGB with the U.S. Web Coated SWOP v2 and sRGB profiles. This reproduces every Volume 1 hex value exactly. Screen colors are approximate and will not match the printed book.
- The Volume 2 data has 161 design combinations, while the publisher lists 165, so up to four may be missing.

## Credits

The color combinations are Sanzo Wada's work, published by Seigensha. This is an unofficial fan project and is not affiliated with Seigensha. Please support the original books.

The two data projects above are MIT licensed. Their notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
