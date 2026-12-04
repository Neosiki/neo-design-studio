# OpenFilm reference

The optional OpenFilm workflow follows the public protocol at commit
`42c46e6ed5cdfafeb1abd4a91f6b61f7c6ddff25` of
[openfilm/openfilm](https://github.com/openfilm/openfilm).
NeoDesign's scaffold, sampler, protection checker and handoff code are original implementations.
OpenFilm's runtime, Studio and NLE writers are not bundled here. References do not imply endorsement.
OpenFilm's name and logo are subject to its separate trademark terms.

The referenced OpenFilm code and documentation are licensed as follows:

MIT License

Copyright (c) 2026 OpenFilm contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.


# Optional line-art-animation

Bundled under skills/line-art-animation/vendor from JDhruv14/line-art-animation,
commit c43d698913cf0ad44f984c7ae14c5348010594d3.
Original MIT license is retained at skills/line-art-animation/vendor/LICENSE.
provenance.json records upstream hashes. NeoDesign adds its own launcher and
Windows guidance; the sole vendored code adjustment sets windowsHide for Chrome.
No endorsement by the original author is implied.

MIT License

Copyright (c) 2026 JDhruv14

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

# Optional shorts-studio (not bundled)

skills/shorts-studio can call the user-installed Python package `edge-tts`
(https://github.com/rany2/edge-tts, install with `pip install edge-tts`) as a separate process.
No edge-tts code is included in this repository; its license and the terms of the
service it connects to are the user's responsibility. Not endorsed by Microsoft or the edge-tts authors.

# Optional beat-sync (not bundled)

skills/beat-sync can call the user-installed Python package `librosa`
(https://github.com/librosa/librosa, install with `pip install librosa soundfile`,
ISC license) as a separate local process. No librosa code is included in this
repository; its license is the user's responsibility. All analysis runs locally —
the audio file is never sent to any external service. Not endorsed by the librosa
project.

# Optional math-explainer (not bundled)

skills/math-explainer can call the user-installed Python package `manim` (Manim
Community Edition, https://github.com/ManimCommunity/manim, install with
`pip install manim`, MIT license) as a separate process to render scenes to MP4.
MathTex/Tex rendering additionally depends on a user-installed LaTeX distribution
(e.g. TeX Live) and `dvisvgm`. No manim or LaTeX code is included in this
repository; their licenses are the user's responsibility. Not endorsed by the
Manim Community or any LaTeX distribution's maintainers.

# Optional webtoon-studio (concept reference only)

The optional webtoon workflow in skills/webtoon-studio was designed after reading the public description of the
webtoon-making steps in [methylo/my-character-skills](https://github.com/methylo/my-character-skills)
(© 2026 HONGS LAB 홍순성, CC BY-NC 4.0). Only the general idea-level sequence
(choose story, choose style and ratio, compose scenes and lines, prepare image prompts, review) informed the design.
No text, prompts, templates, code, images or other files from that repository are copied or bundled.
The guide, recipes, prompt templates and webtoon-studio.mjs are original implementations released under this repository's MIT license.
This reference does not imply endorsement by the original author.
