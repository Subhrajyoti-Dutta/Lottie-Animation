# 009 Upload kit

Timestamps below come from the cloud draft narration (2026-12-21, 18:24). The `final` job re-times the
narration; re-read `narration/timing.json` after it and update the chapter times if they moved
(`python3 -c` snippet at the bottom).

## Title options (pick: 1)

1. **Why You Could Survive the Worst Fall, but Die From a Tiny One** (pick: it is the promise of the whole video, and honest)
2. She Fell 10 km and Lived. So Why Do Tiny Falls Kill?
3. It's Not the Fall That Kills You. It's the Stop.
4. The Deadliest Fall Isn't From a Plane
5. Survive 10 km, Die From 1.7 m: The Physics of Falling

Editorial choice made while the user was away: title 1 (the one from the approved topic list).

## Description

A flight attendant fell more than 10 km without a parachute and lived. Meanwhile, falls on flat ground kill hundreds of thousands of people every year. How can both be true? It's physics: falling has a speed limit, and what matters is not how far you fall, but how suddenly you stop. We meet four real survivors (Vesna Vulović, Nicholas Alkemade, Alan Magee and Juliane Koepcke), drop two eggs, ride a rocket sled, and find out why the most dangerous fall of your life is probably the one in your living room. Plus: what actually helps.

Real people in this video are played by our cast, with name tags. Numbers marked "estimate" are our own rough physics; numbers with a source are from the studies listed below.

This video is for general education and is not medical advice. A bad headache, sleepiness or confusion after a knock to the head is an emergency: get medical help.

Chapters
0:00 Hook
1:16 Falling Has a Speed Limit
4:01 The People Who Fell From the Sky
8:41 It's Not the Fall, It's the Stop
11:15 The Tiny Fall
13:41 Why Tiny Falls Are So Dangerous
16:40 The Danger We Don't See
17:41 Outro

Sources
- WHO, Falls fact sheet: https://www.who.int/news-room/fact-sheets/detail/falls
- CDC NCHS Data Brief 532 (US fall deaths 65+, 2023): https://www.cdc.gov/nchs/products/databriefs/db532.htm
- CDC, Older Adult Falls Data: https://www.cdc.gov/falls/data-research/index.html
- CDC, Facts About Falls: https://www.cdc.gov/falls/facts.html
- CDC, Older Adult Fall Prevention: https://www.cdc.gov/falls/prevention/index.html
- CDC STEADI, Risk Factors for Falls: https://www.cdc.gov/steadi/media/pdfs/STEADI-FactSheet-RiskFactors-508.pdf
- AIHW, Falls in older Australians 2019-20: https://www.aihw.gov.au/reports/injury/falls-in-older-australians-2019-20-hospitalisation/contents/which-types-of-falls-resulted-in-hospitalisation-a
- Guinness World Records, highest fall survived without a parachute: https://www.guinnessworldrecords.com/world-records/highest-fall-survived-without-parachute
- Guinness World Records, How Vesna Vulović survived (2022): https://www.guinnessworldrecords.com/news/2022/4/how-vesna-vulovic-survived-the-highest-fall-ever-with-no-parachute-697786.html
- Radio Prague International (2009 claim): https://english.radio.cz/node/8588548
- University of Illinois Physics Van, terminal velocity: https://van.physics.illinois.edu/ask/listing/15562
- J. B. S. Haldane, On Being the Right Size (1926): https://www.marxists.org/archive/haldane/works/1920s/right-size.htm
- RAF Museum, The Indestructible Alkemade: https://www.rafmuseum.org.uk/blog/the-indestructible-alkemade/
- US Air Force, John Paul Stapp: https://www.af.mil/News/Article/555822/60-years-later-earning-the-title-the-fastest-man-on-earth/
- F. Lidz, She Fell Nearly 2 Miles, and Walked Away (NYT 2021, via The Irish Times): https://www.irishtimes.com/life-and-style/people/she-fell-3km-out-of-the-sky-and-walked-away-1.4600329
- URMC on Cheng et al., Journal of Trauma (2010): https://www.urmc.rochester.edu/news/story/3020/for-elderly-even-short-falls-can-be-deadly.aspx
- UChicago Medicine, Epidural hematoma: https://www.uchicagomedicine.org/conditions-services/neurology-neurosurgery/neurosurgery/epidural-hematoma
- ABC News on Natasha Richardson (2009): https://abcnews.com/Entertainment/Movies/story?id=7119825
- NHS, Subdural haematoma: https://www.nhs.uk/conditions/subdural-haematoma
- Uno et al., Neurologia medico-chirurgica (2017): https://pmc.ncbi.nlm.nih.gov/articles/PMC5566699
- Downey et al., World Journal of Orthopedics (2019): https://pmc.ncbi.nlm.nih.gov/articles/PMC6428998
- Berggren et al., BMC Geriatrics (2016)
- NIH NIAMS, Osteoporosis: https://www.niams.nih.gov/health-topics/osteoporosis
- Background on Alan Magee, Juliane Koepcke, Vesna Vulović and the parachute landing fall: Wikipedia articles and the sources they cite (full list in sources.md)

Credits
Animation, characters and all artwork: Behind the Questions (drawn, no stock footage or photos).
Music and sound effects: made from code for this channel (shared/audio/LICENSES.md).
Narration voice: Microsoft Edge text to speech (en-US Brian).

## Tags

falls, physics of falling, terminal velocity, Vesna Vulovic, Juliane Koepcke, Nicholas Alkemade, Alan Magee, survived fall without parachute, why falls are dangerous for elderly, fall prevention, hip fracture, epidural hematoma, talk and die, John Paul Stapp, it's not the fall it's the stop, science explained, animated science, pop science, Behind the Questions

## Files

- Video: `out/009/final-vN/009-fall-survival-1080p60.mp4` (and the 8K60 file when the orchestrator renders it)
- Captions: `out/009/final-vN/*.srt` (upload as English captions; subtitles are never burned in)
- Thumbnails: rendered by the `thumbs` job from `videos/009-fall-survival/thumbs.json` (pick 1: "Survive 10 km, Die From 1.7 m?")

## YouTube settings checklist

- [ ] Title (option 1) and description above, chapters pasted with 0:00 first
- [ ] Thumbnail 1 uploaded
- [ ] English captions (.srt) uploaded
- [ ] Category: Education; language English; captions certification: none needed
- [ ] Made for kids: No (falls, deaths and injuries are discussed)
- [ ] Altered or synthetic content: Yes for the synthetic narration voice, if YouTube asks about realistic synthetic media; the animation is clearly animated
- [ ] Paid promotion: No
- [ ] End screen: link to video 010 (Yellowstone) when it is live, plus subscribe
- [ ] Re-check before publishing: WHO fall deaths figure (fact sheet is updated from time to time) and the CDC 2023 figure

## Re-reading chapter times after the final narration

```
python3 -c "import json;t=json.load(open('videos/009-fall-survival/narration/timing.json'));P=t['paragraphs'];pc=None
for i,p in enumerate(P):
  if p['chapter']!=pc: s=0 if i==0 else P[i-1]['end'];print('%d:%02d'%(s//60,s%60), t['chapters'][p['chapter']]['title'].split('. ',1)[1]);pc=p['chapter']"
```
