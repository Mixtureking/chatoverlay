# Genshin Themed avatar icons

Install the image converter once with `python -m pip install -r requirements.txt`, then run `python download_icons.py` to fetch the 23 Themed outfit icons listed in `manifest.json`. The CDN serves WebP, so the downloader converts each source to a 256 × 256 PNG. Generated files follow this naming format:

`<Character> · Round icon · Genshin Impact 1.png`

Upload all generated PNGs to `icon/Icon_Themed` in `Mixtureking/chatoverlay`. Then paste the updated `script.js` into Streamlabs. Viewers can use `!setavatar <Genshin Character> 1`, for example `!setavatar Kamisato Ayaka 1`.

Source: [Genshin Impact Wiki — Character Outfit](https://genshin-impact.fandom.com/wiki/Character_Outfit), Themed section. These are the outfit icon assets from that table.
