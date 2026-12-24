# Upload kit: video 001, "What Happens If You Fall Into a Black Hole?"

Written 2026-12-24 for the 4K60 lossless final (normal narration, 18:35).
Final files: `~/Videos/001 Black Hole Fall/final/` (black-hole-fall-2160p60-v3.mp4,
black-hole-fall-v3.srt). Everything to paste or upload is also copied into
`final/youtube-upload/`.

| What YouTube asks for | File in `final/youtube-upload/` |
|---|---|
| Title | title.txt |
| Description (chapters, sources and credits included) | description.txt |
| Tags | tags.txt |
| Subtitles (English) | black-hole-fall.srt |
| Thumbnail | thumb1.png (thumb2.png is the spare) |
| Pinned comment (optional) | pinned-comment.txt |
| Chapter list on its own (already in the description) | chapters.txt |

In the repo these texts live in `upload/`. `python3 upload_chapters.py --write` refreshes the chapter times.

Choices marked (my choice) were made while the user was away; change them freely.

## Title

1. **What Happens If You Fall Into a Black Hole?** (my choice: it is exactly what
   people search for, and the video answers it; the thumbnail carries the twist)
2. Fall Into a Black Hole: Your Friend Sees You Freeze, Then Vanish
3. Two Friends, One Black Hole, Two True Stories
4. You'd Cross a Black Hole's Edge Without Feeling a Thing

## Thumbnail

Two options, drawn from the video's own cast and black hole (thumbs.json, poster mode),
saved at 3840x2160 (YouTube's recommended size, checked 2026-12-24):

1. **"She Froze. Then Vanished."** Bo in his ship, Stella at the edge of a giant black hole
   (my choice: it pairs with the plain search title and teases the two-stories twist).
2. "12 Seconds Left / Inside a Black Hole": Stella in front of the black hole.

## Captions

Upload `black-hole-fall.srt` as English (the same file as `final/black-hole-fall-v3.srt`). Subtitles are not burned into the video.

## YouTube settings checklist

- [ ] Upload the video as Private first: it is lossless H.264 (High 4:4:4 Predictive), and YouTube recommends
      High profile, so check that it processes. If it fails, a CRF 1 copy uses High profile.
- [ ] Account verified (needed for videos over 15 minutes and for a custom thumbnail)
- [ ] Title, description and tags pasted (description is under YouTube's 5,000 characters)
- [ ] Thumbnail uploaded (thumb1.png, or thumb2.png)
- [ ] Captions: upload the .srt as English
- [ ] Audience: not made for kids (general-audience science) (my choice)
- [ ] Altered or synthetic content: answer "No" (my choice). YouTube asks about *realistic*
      content; its help page lists a fully animated video as not needing disclosure. This is a
      cartoon, and the synthetic narrator imitates no real person. Check the question's
      wording at upload time.
- [ ] Category: Science & Technology; language English
- [ ] Licence: Standard YouTube licence
- [ ] End screen (the last 20 s, from about 18:15): the video leaves three empty frames for it.
      Add "Subscribe" on the circle at the left, and two "Video" elements on the two frames at the
      right (for example "Most recent upload" and "Best for viewer"). Turn on the grid and snap
      each element onto its frame. The video names no next video on purpose (posting order is open).
- [ ] Chapters: the list in the description starts at 0:00, has 10 entries, each longer than 10 s

## Things to re-check before publishing

- "One of the closest black holes we know of is called Gaia BH21, about 650 light-years away"
  (ESA Gaia DR4, 2 Dec 2026; it replaced Gaia BH1). The line says "one of the closest" on purpose:
  Gaia BH27 (about 420 light-years, a preprint from 3 Dec 2026, not yet peer reviewed) may soon be
  confirmed as closer. "One of the closest" stays true either way. Search for news before posting.
- Everything else (EHT images, NASA 2024 simulation, 1916 Schwarzschild, 1974 Hawking,
  2012 firewall) is settled history.

Sources for the YouTube rules used here:
- Chapters: https://support.google.com/youtube/answer/9884579
- Thumbnails: https://support.google.com/youtube/answer/72431
- Videos over 15 minutes: https://support.google.com/youtube/answer/71673
- Upload format: https://support.google.com/youtube/answer/1722171
- Altered or synthetic content: https://support.google.com/youtube/answer/14328491
