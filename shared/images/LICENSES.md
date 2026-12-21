# Image licences

Every real picture used by the channel must be listed here with its source, credit and licence,
and in `shared/images/images.json` (which the download script reads). Only pictures that allow
commercial use on YouTube (monetised) may be added. The credit must also be shown on screen
while the picture is visible, and repeated in the video description.

The picture files are not stored in Git (media rule). Download them on the laptop with:

    python3 tools/images/fetch_images.py

| File (public/img/) | What it is | Source page | Credit (show exactly) | Licence | Commercial use | Changes | Checked |
|---|---|---|---|---|---|---|---|
| eht-m87.jpg | First image of a black hole, M87* (2019) | https://www.eso.org/public/images/eso1907a/ | EHT Collaboration | CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), per ESO usage terms https://www.eso.org/public/outreach/copyright/ | Yes, with credit | Cropped to a square, resized | 2026-12-21 |
| eht-sgra.jpg | First image of Sagittarius A*, Milky Way centre (2022) | https://www.eso.org/public/images/eso2208-eht-mwa/ | EHT Collaboration | CC BY 4.0, per ESO usage terms (same link) | Yes, with credit | Cropped to a square, resized | 2026-12-21 |
| nasa-plunge.jpg | Frame from NASA's 2024 black hole plunge visualisation | https://svs.gsfc.nasa.gov/14576 | NASA's Goddard Space Flight Center/J. Schnittman and B. Powell | NASA media: generally not copyrighted; NASA asks to be acknowledged as the source (https://gpm.nasa.gov/image-use-policy) | Yes, as long as no NASA endorsement is implied and no NASA logo is used | Resized | 2026-12-21 |
| nps-biscuit-basin-2024.jpg | Debris on the Biscuit Basin boardwalk after the 23 July 2024 hydrothermal explosion (Yellowstone) | https://www.usgs.gov/media/images/yellowstone-national-park-staff-after-biscuit-basin-hydrothermal-explosion-july-2024 | National Park Service | Public domain (USGS page lists it as Public Domain; NPS photo) | Yes | Cropped to the debris only, without the park staff; resized | 2026-12-21 |

## Rules for these pictures

- CC BY 4.0 (ESO/EHT): keep the credit readable and unaltered, say if the picture was changed
  (we crop and resize), and link the source and licence in the description. Do not suggest that
  ESO or the EHT endorses the channel. Do not use the ESO logo.
- NASA: credit NASA as the source, never imply NASA endorses the channel, never use the NASA
  logo ("meatball"), and never use pictures with identifiable people without their permission.
- Real people are still played by the cast with name tags. No portraits of real people.

## Adding pictures later

Accept: public domain, CC0, CC BY, or official agency media that clearly allows commercial use.
Do not use: CC BY-NC, CC BY-ND (we crop), "editorial use only", stock sites without a paid
licence, film or TV stills, or anything with unclear terms. Add one row here and one entry in
`images.json` per picture, with the date the licence was checked.
