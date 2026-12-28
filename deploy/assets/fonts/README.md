# Chinese font (字由点字玄真宋)

字由点字玄真宋 is a commercial font. After you buy a web-font licence from 字由 (hellofont.cn),
convert the font to WOFF2 and save it here as:

    tcm-xuanzhen-song.woff2

Then run `python3 tools/build_site.py`. Every Chinese page (/zh/) will use it automatically.
Until the file is here, the Chinese pages use 思源宋体 (Noto Serif SC), which is free for commercial use.


Update (Dec 2026): the Chinese pages now use a sans stack (Noto Sans SC, then the system sans fonts) for
legibility, so this serif display font is no longer referenced by site.css.

## smiley-dfy.woff2

Subset of Smiley Sans (得意黑) 2.0.1 by atelierAnchor, SIL Open Font License 1.1, https://github.com/atelier-anchor/smiley-sans. Used only for titles and prices on /marketing-services. It holds Latin plus the characters in the package names; add characters when a new service is named.

## douyin-yr.woff2

Subset of Douyin Sans (抖音美好体) by ByteDance, SIL Open Font License 1.1, https://github.com/bytedance/fonts. Only the characters in the offer line of the Malaysian yearly plan card (`.yo-band`). Add characters when that wording changes.
