---
title: "Using AI to Make a Cup Holder"
date: 2026-12-18
author: Tyler Miller
description: "I gave an AI agent some pictures and measurements of my C2500. Eight revisions later, I’m still messing with a cup holder."
draft: false
slug: using-ai-to-make-a-cup-holder
tags: [AI, Hermes, 3D Printing]
build:
  publishResources: false
photos:
  - src: bottles.png
    alt: Two 24-ounce Faygo bottles in the printed cup holder on the C2500 dashboard
  - src: installed.png
    alt: Front view of the white cup holder on the pullout with the threaded thumbwheel between the wells
  - src: inserts.png
    alt: Top view showing the three green fingers of each removable insert
---

In my last post I wrote about switching this site over to Hugo. Apparently I got that working well enough to leave it alone for almost two years.

Since then I’ve switched to using [Hermes Agent](https://hermes-agent.nousresearch.com/), an open-source AI harness from [Nous Research](https://nousresearch.com/). If you’re wondering what the hell a harness is, it’s the software that lets the AI model use tools on my end. I can swap out the model and keep the same setup.

If you want to give Nous Portal a shot, here’s [my referral link](https://portal.nousresearch.com/r/millerapps).

One of the more interesting things I’ve been messing around with lately is 3D modeling. I set up a separate [Hermes](https://hermes-agent.nousresearch.com/) profile called Caliper and hooked it up to [SolidCraft](https://solidcraft.io/). That lets Caliper build a CAD model, take measurements and make changes to it.

I’ve also been looking into [Anomaly](https://anoma.ly/)’s [Baku](https://anoma.ly/baku/), which lets an agent work in Blender without opening the GUI.

{{< logo-row >}}
{{< figure src="https://raw.githubusercontent.com/NousResearch/hermes-agent/main/assets/nous-girl-white.svg" alt="Nous Girl by Nous Research" width="56" link="https://nousresearch.com/" >}}
{{< figure src="https://solidcraft.io/brand/solidcraft.svg" alt="SolidCraft logo" width="52" link="https://solidcraft.io/" >}}
{{< figure src="https://raw.githubusercontent.com/anomalyco/baku/main/assets/logo/baku-dark.svg" alt="Baku by Anomaly" width="128" link="https://anoma.ly/baku/" >}}
{{< /logo-row >}}

So naturally, I used [SolidCraft](https://solidcraft.io/) to make a cup holder for my truck.

I gave Caliper some pictures and measurements of the pullout in my C2500. We went back and forth on how to mount a double cup holder without permanently modifying anything.

By the fourth revision I had the double cup holder printed and installed. There’s a slot in the bottom of the pullout that the little T-shaped foot slips through. I give it a quarter turn so it catches on both sides, then snug it up with the thumbwheel between the two cups. Even the threads are printed.

Lately I’ve been messing with removable inserts for smaller drinks. The trick is getting the insert to hold on to the cup without coming out with it every time I take a drink.

By revision eight we were down to tenths of a millimeter. The hole is 92 mm across. The ring on the insert is 92.1 mm. The idea is that the ring stays put while the three little fingers flex to let go of the cup.

{{< project-previews >}}
{{< figure src="r04-assembly.png" link="r04-assembly.png" alt="Double cup holder with an orange thumbwheel between the wells and a green T-shaped foot underneath" caption="R04 · Double cup holder" >}}
{{< figure src="flex08.png" link="flex08.png" alt="Removable insert with three flexible fingers rising from a continuous ring" caption="R08 · Removable insert" >}}
{{< /project-previews >}}

{{< photo-gallery >}}

I’ve put a ridiculous amount of thought into a cup holder.

The cup holder is still a work in progress. Knowing me, I’ll be on revision twelve by the time you read this.

If you want to mess around with these, you can grab the [double cup holder (R04, ZIP)](r04-cup-holder.zip) and the [removable insert (R08, ZIP)](r08-insert.zip). Both ZIPs have the editable SolidCraft files and the 3MF files you can open in your slicer.

I still love and hate AI in about equal measure. For a long time I was barely scratching the surface of what I could do with it. Now I’m cranking out all kinds of crazy stuff in minutes that would’ve taken me hours to do on my own.

AI really is a crazy, wonderful, and scary piece of technology.
