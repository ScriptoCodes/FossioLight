---
title: "FossioLight"
github: "https://github.com/ScriptoCodes/FossioLight"
description: "This watch is a low-power LED Charlie-Plexed PCB mod of the Fossil JR1492."
created_at: "2026-12-19"
total_time: "31.33"
---

## October 4, 2026

This was my first watch prototyping session where I layed out the design I was going to use.

- Made a requirement for a slim PCB case
- Settled on Charlieplexed 0603 LEDS
- Considered between the CR2032 and thin rechargable LIPOs
- Also considered the NUOVO Classic 41mm as a potential option for watch case

## October 5, 2026

I breifly debated with ChatGPT between using a shake detection to turn on the watch, tap detection (like in apple watches), and buttons. I ended up settling on buttons to prevent false alarms.

## October 6, 2026

I selected the battery and watch shell.

- Choose not to use coincell LIPO because they are novel, expensive, have limited power capacity, and require custom charging
- Decided to use the EHAO LP302025 or another similar LIPO
- Also decided to use the Fossil as the shell because it had a large amount of space, was metal, and had 4 buttons on the side built in.

## October 7, 2026

Purchased a parts only Fossil Nate Stainless Steel from ebay.

![alt text](images/image.png)

## December 18, 2026

### Timestamps: 4:16 PM to 9:30 PM

After a while of school, I decided to touch the project again. During this session I finished most of the PCB schematic.
- SPENT AN HOUR DEBUGGING ON HOW TO REMOVE THE DAMN LED SILKSCREEN
- Recovered `charlieplexxer.py` 
- Wrote `ledarranger.py`
  - Placing the all 53 LEDS by hand to form a 8 pattern is very tedious
  - `ledarranger.py` places 4 groups of LEDS in this pattern:
    - <img src="images/image-11.png" width=40>
    - To make any number middle number is not needed so we can cut down on 2 LEDS
- Fixed various floating connectings


**Total time spent: 5 hours**



## December 19, 2026: Unlogged

### Timestamps: 9:00 AM to 2 PM

- Decided how to charge watch
  - The fossil has a small opening through the side which can allow me to insert a dupont cable through it
- Added pullup resistors to i2c and ics
- Created a project github
- Edited `ledarranger` to generate LEDs in portrait orientation instead of landscape to save space
- Determined the precise physical layout of the fossil watch
    - Took a picture of the watch loaded into onshape and constructed a schematic with the spacings of the side buttons.
- Completed part of the led trace routing and vias
- Found and placed vertical push button footprints for the PCB sides

![alt text](images/image-9.png)

**Total time spent: 4 hours**



## December 19, 2026: Logged

### Timestamps: 2:00 PM to 3:23 PM
**All logs past this point are real. Earlier entries were reconstructed using my ChatGPT conversation history. Before I found out about Hack Club, I was not documenting my development progress :( .**
- Organized files into folders Code and PCB
- Created much of the `JOURNAL.md` and `README.md` you are reading (:

![alt text](images/image-1.png)

**Total time spent: 1.5 hours**

## December 20, 2026

### Timestamps: 6:00 PM to 6:19 PM

- Started working on some of the power tracks
- Rearranged power capacitors
- Decided to merge VBAT and VCC1 nets
- Aligned LEDS to be at the bottom

![alt text](images/image-8.png)

**Total time spent: 20 mins**

## December 22, 2026: Routing CHRLY traces

### Timestamps: 3:52 4:09 4:40 5:13 6:06 7:30

Trace routing. Honestly, my trace routing probably could be more efficent. I am slightly concerned about trace length and proximity, but it will probably be fine.

- Finished routing rv3082-c7
- Finished routing ALL CHRLY traces
  - The CHRLY nets aren't neccessarly all in order. One CHRLY-1 net from an LED might be seperated by 10mm. To make things worse the LEDs and other traces block me from making a clear direct path
  - I had to do a complex network of vias and spaghetti routing
  - This image is pretty indicative of the problem:
    - <img src="images/image-0.png" width=200>
- Started fixing some of the DRC violations

![alt text](images/image-3.png)

**Total time spent: 4h**

## December 23, 2026: Routing and Fixes

### Timestamps: 12:39 2:28 8:34 8:56

ALMOST DONE ROUTING PCB!!!!

- Added a data pad for the attiny
- Fixed the decoupling capacitor between the rtc and power.
- Fixed PCB 3d model issue
- Added button footprints
- **Routed pc0, pc1, pc2, pc3**
  - The pcs are the data pins from the 4 pushbuttons
  - Routing them was no easy task because many of them were on the outskirts of back layer, while the attiny was in the dense center
  - In the center were almost like walls of traces that stoped me from viaing out to connect the pcs
  - I ended up having to restructure the traces to allow vias for pc1-pc3 to escape through the bottom. Then traces would connect from pc1-pc3 vias and route along the perimeter to reach the buttons rather than routing directly towards them

![alt text](images/image-7.png)

**Total time spent: 5h**

## December 24, 2026: Main PCB Debugging

### Timestamps: 11:00 12:20 2:04

- Routed i2c pull up resistors
- Added silkscreen visuals
- Added resetable fuse
- Fixed ~100 DRC errors
  - A vast majority of these errors were silkscreen issues, so I just deleted most of the silkscreens :D
  - For many of them, I simply vibecoded custom design rules
- Updated resistors and capacitors
  - Many of them used these really annoying tiny 0201 footprints
  - I did this because that was the first option that showed up and they were small and easy to route
  - 0201s are like impossible to assemble and not very durable, so I replaced them with bigger footprints like the 0402 and 0603
- Centered top and bottom leds
- Settled on a 4 button layout to set timer settings and time shift

![alt text](images/image-4.png)

**Total time spent: 3h**

## December 25, 2026: PCB Finalization 1

### Timestamps: 6:22, 7:11 to 8:30

There is this issue where the KICAD wants me to bridge the two pads of the fuse because they end up being on the same trace

- Fixed fuse issue by making a new trace called fuseout
- Synced schematic and footprints
  - While removing 0201 footprints I edited the footprints to bigger footprints within PCBNEW. However, since it was within PCBNEW and not schematic, when I updated PCBNEW from the schematic I lost the new footprints
  - Which is why I fixed it (:
- Added subbullet points to many of these logs and recovered images from previous days
- Connected thermal pad of charging ic to GND
  - Datasheet requires it
- Removed stray resistors and capacitors that were floating outside of edgecut
- Resized all vias so they are 0.6mm diameter and 0.3mm hole
- Started to model full PCB in onshape
  - Realized that PCB is too tall to fit in case most likely because of the JST footprint

![alt text](images/image-6.png)

**Total time spent: 2h**

## December 26, 2026: PCB Finalization 2

### Timestamps: 3:37 PM 4:54 5:14 6:30 7:41

- Replaced JST
  - My old JST was way too big and was vertical. I found a new horizontal JST for LiPOs that was appropriate
  - Updated PCB models to include new JST
- Filled out BOM
  - I spent a lot of time finding all the BOM components
  - I ended up settling for orange leds bc they contrast well against the blue tinted glass of the fossil
  - I wish someone could code a software that searches through JLCPCB parts more easily cuz I hate the JLCPCB

![alt text](images/image-5.png)

**Total time spent: 4h**

## December 27, 2026: Github Work

### Timestamps: 12:00 12:20 9:00 9:30

- Made README more detailed and added some images
- Decided on the button schema to actually interact with watch

![alt text](images/diagram.jpg)

**Total time spent: 1h**

## December 28, 2026: JLCPCB Battle

### Timestamps: 9:00 9:27

- Got JLCPCB to correctly proccess my CSV
  - I kept uploading the wrong BOM because I added the Part Number in the symbols editor instead of the normal way
  - I used this plug to export for PCBWAY but it turned out it generates the wrong output for JLCPCB
  - My component placement kept getting screwed up because JLCPCB proccess pick and place weirdly.
  - I had to get a seperate JLCPCB plug in to export properly

![alt text](images/image-14.png)

**Total time spent: 30m**

