# FossioLight
## Overview
The FossioLight is a low power electronic LED watch. The watch's main body comes from a hollowed out Fossil Nate Stainless Steel JR1492. The FossioLight's dial is a black PCB.
## Why?
Like most of my projects this idea randomly formulated in my head. I really need a watch and I always loved the look of old money metal watches, but at the same time I kinda struggle to read analog dials. I also at around the same time was watching some videos about nixie tube displays and thought they looked sick. Unfourtenalty, nixie tubes are expensive and hard to intergrate into compact pcbs. So I choose to settle for a led matrix for the same retro tech look.
## Architecture
### Board and LEDs
This watch needs to be able to run for long periods of time without charging. I am fairly new to low power and embedded programming, so I choose the ATtiny1616 as the board. The ATtiny1616 is more beginner friendly than a fancy STM and can be coded with Arduino. To control the LEDs I choose to use Charieplexing. Charlieplexing is nice because it allows direct LED control without a dedicated driver ic, uses few components, and takes up minimal space. 
### Power
To power this watch, a LIPO battery that fits in this watch and has a voltage range is 3.7v to 4.2v will be used. We also utilize the MCP73831-2 to charge the lipo
## AI Usage
ChatGPT was used as a supporting tool in the creation of this project. The original concept, engineering dierection, PCB placement, schematic placement, and PCB layout was made by me. However because this is my first PCB, I am not super knowledegeable about ics, battery management, and footprints. I used ChatGPT to research, compare components, understand datasheet, and troubleshoot. For example, I knew I needed this project to be power-efficent, so I asked ChatGPT what are the right low power MCUs to use for this project. Certain sections of the code like `ledarranger.py` were also vibecoded.