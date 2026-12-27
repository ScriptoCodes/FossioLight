# FossioLight
<p align="center">
  <img src="images/image-12.png" width="32%" />
  <img src="images/image-13.png" width="32%" />
  <img src="images/image.png" width="32%" />
</p>

## Overview
The FossioLight is a low power electronic LED watch. The watch's main body comes from a hollowed out Fossil Nate Stainless Steel JR1492. The FossioLight's dial is a PCB.
## Why?
Like most of my projects, this idea randomly formed in my head. I really need a watch, and I always loved the look of old money metal watches, but at the same time I kinda struggle to read analog dials. I also, at around the same time, was watching some videos about nixie tube displays and thought they looked sick. Unfortunately, nixie tubes are expensive and hard to integrate into compact PCBs. So I chose to settle for an LED matrix for the same retro tech look.
## File Structure
- `images/`: images for the journal
- `AUTOMATION/`: Charlieplex LED placer scripts
- `MODELS/`: 3d models
    - `full.step`: rough 3d render of entire watch including case
    - `PCB.step`: The PCB step render
-  `PCB/`: actual Kicad files
    - `sorenianwatch.kicad_sch`: PCB schematic
    - `sorenianwatch.kicad_pcb`: PCBnew file
    - `BOM.csv`: BOM files
    - `pcbway_production/`: Export files including Gerber, Centroid and more
        - This project is using JLCPCB, its just the the pcbway plug in makes it easy to export
## Usage
See `MANUAL.md` for instructions on how to actually use the watch.

## Architecture
### Board
This watch needs to be able to run for long periods of time without charging. I am fairly new to low power and embedded programming, so I choose the ATtiny1616 as the board. The ATtiny1616 is more beginner friendly than a fancy STM and can be coded with Arduino. 
### Display
To control the LEDs I choose to use a method known as Charieplexing. Charlieplexing is nice because it allows direct LED control without a dedicated driver ic, uses few components, and takes up minimal space.
### Clock
This project uses the RV-3028-C7 a RTC to keep the time. The RTC communicates over I2C and has timer functionality. This project does not use a backup battery because the watch is rechargable.
### Power
To power this watch, a LIPO battery that fits in this watch and has a voltage range from 3.7v to 4.2v will be used. We also utilize the MCP73831-2 to charge the lipo.
## AI Usage
ChatGPT was used as a supporting tool in the creation of this project. The original concept, engineering dierection, PCB placement, schematic placement, and PCB layout was made by me. However because this is my first PCB, I am not super knowledegeable about ics, battery management, and footprints. I used ChatGPT to research, compare components, understand datasheet, and troubleshoot. For example, I knew I needed this project to be power-efficent, so I asked ChatGPT what are the right low power MCUs to use for this project. Certain sections of the code like `ledarranger.py` were also vibecoded.