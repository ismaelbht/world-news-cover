# The World Today

A magazine-style editorial cover for make.fun's **“Sum up 4 December's world news in one image”** bounty. The dense central collage connects the attacks on Kyiv, flooding in Gaza, AI-chip scrutiny in Washington, climate policy in Canada, diplomacy at the UN and Davos, Venezuela's political return, and the reported space-weapon test.

The art uses a restrained newsprint palette and original symbolic illustration. It follows the hierarchy of a serious current-affairs cover while using its own masthead and composition.

## Entry program

The submission entrypoint is `main.py` (Python 3.13):

```sh
python3 main.py
```

The grader sets `MAKEFUN_OUTPUT_DIR=/output`; the program copies the fixed `cover.png` there as `entry.png`. It makes no network calls and writes identical bytes on every run.

## Rebuild the cover locally

`build_cover.py` composes the typography and generated collage in `artwork.png`. It uses Pillow and the system fonts listed in the script; it is an authoring aid and is not called by the submission entrypoint. Run it from this folder with `python3 build_cover.py`.

## Reporting references

- [AP: Russian strikes hit a Kyiv shopping mall](https://apnews.com/article/c46876006df0b3579938a48d934652c6)
- [AP: Heavy rain floods shelters in Gaza](https://apnews.com/article/9e75a295d3fb01036a73ab0c8fd96e6c)
- [AP: Nvidia delays a filing as its chip investigation grows](https://apnews.com/article/0c915a08f80750566fd90d8086f9e270)
- [AP: Canada will miss its 2030 climate target](https://businessmirror.com.ph/2026/12/04/carney-concedes-canada-will-miss-climate-targets-shifts-to-investment-led-plan/)
- [AP: UN has not agreed on its next secretary-general](https://apnews.com/article/un-secretary-general-security-council-guterres-b842a4f55059c60a5853507c109ad259)
- [AP: Lagarde offered the World Economic Forum's top job](https://apnews.com/article/christine-lagarde-world-economic-forum-switzerland-ecb-fb46298e6778b85c45fcd6315525a5d5)
- [AP: Edmundo González returns from exile](https://apnews.com/article/37d39d9db59fbf1b3a1e598006a8eaf6)
- [Reuters: China tested a new space weapon in orbit, sources say](https://www.investing.com/news/world-news/exclusivechina-tested-new-space-weapon-in-orbit-in-october-sources-say-5059178)

The image is an editorial summary rather than a claim to depict every event from the day. “Reported” qualifies the space-test headline because the account was based on reported sources and its outcome was unclear.
