# Resolution Broke Line

![make.fun competition](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)
![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/649431326-commits/resolution-broke-line/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/649431326-commits/resolution-broke-line/reward.svg)

An entry for [The Resolution I Already Broke: One Funny Line](https://make.fun) on make.fun: a single funny line (at most 160 characters) confessing the New Year's resolution already broken, and how.

## Run

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` (override the destination with the `ENTRY_OUTPUT` environment variable) and prints it. The program validates that the line is non-empty, single-line, and within the 160-character limit before writing.
