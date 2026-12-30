---
title: "Using AI to Make a Cup Holder"
date: 2026-12-18
author: Tyler Miller
description: "The cup holders in my C2500 suck. I used Hermes and SolidCraft to design a new one without ever opening SolidCraft."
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

Well, the cup holders in my truck suck. There was only one that was useful at all. The other two were more or less there for looks.

I have a 3D printer. And I honestly didn’t even think to buy a cup holder.

I used AI for the 3D modeling out of sheer laziness. I’ve done it before. I can do it. But I didn’t feel like it.

This was my very first attempt at using [Hermes](https://hermes-agent.nousresearch.com/) and [SolidCraft](https://solidcraft.io/) together, and I never actually opened SolidCraft. At all. I just saw it was open source and had an MCP server.

I set up a separate Hermes profile called Caliper for CAD work. I believe the first thing I asked Caliper to make was the cup holder for the truck. I gave it just a description and later some measurements and a few pictures.

It was pretty close, but not quite. I think it took around four revisions to get the cup holder dialed in. Mostly the attachment mechanism and the alignment. And then the insert with the little fingers to hold coffee cups took two revisions.

There’s a slot at the bottom of the cup holder pullout in my C2500. I used a 3D-printed threaded rod with a hook of sorts. The rod and the printed nut held the cup holder in place. That was entirely my idea.

{{< project-previews >}}
{{< figure src="r04-assembly.png" link="r04-assembly.png" alt="Double cup holder with an orange thumbwheel between the wells and a green T-shaped foot underneath" caption="R04 · Double cup holder" >}}
{{< figure src="flex08.png" link="flex08.png" alt="Removable insert with three flexible fingers rising from a continuous ring" caption="R08 · Removable insert" >}}
{{< /project-previews >}}

It worked well enough. It’s still in there.

{{< photo-gallery >}}

It worked damn well for not having to touch CAD software. I was quite impressed.

If you want to mess around with these, you can grab the [double cup holder (R04, ZIP)](r04-cup-holder.zip) and the [removable insert (R08, ZIP)](r08-insert.zip). Both ZIPs have the editable SolidCraft files and the 3MF files you can open in your slicer.

Since setting it up, I’ve done a couple other projects with it. Most of them have come out better than I probably would’ve done on my own. I’d only done a little CAD work before, and I hadn’t touched it in probably two years.

I made a couple hooks for mounting around the house and an insert for a coffee table organizer that holds an Apple TV remote.

It’s still a love-hate type deal. I’d say AI has its uses, but to feel connected to a project, you still have to get a little hands-on. As for complete automation of a project? Oh yes. I must say I love that part.

It depends on the project for sure, but mostly AI does the things I don’t really want to do. So, in the case of designing these, sure, I could do it, but why waste my time when I can utilize a tool that can do it much quicker and iterate on revision after revision without getting tired or stressed?

---

I used [Hermes Agent](https://hermes-agent.nousresearch.com/) from [Nous Research](https://nousresearch.com/) with [SolidCraft](https://solidcraft.io/) for this project. If you want to give Nous Portal a shot, here’s [my referral link](https://portal.nousresearch.com/r/millerapps).

I’ve also been looking into [Anomaly](https://anoma.ly/)’s [Baku](https://anoma.ly/baku/), which lets an agent work in Blender without opening the GUI.

{{< logo-row >}}
{{< figure src="https://raw.githubusercontent.com/NousResearch/hermes-agent/main/assets/nous-girl-white.svg" alt="Nous Girl by Nous Research" width="56" link="https://nousresearch.com/" >}}
{{< figure src="https://solidcraft.io/brand/solidcraft.svg" alt="SolidCraft logo" width="52" link="https://solidcraft.io/" >}}
{{< figure src="https://raw.githubusercontent.com/anomalyco/baku/main/assets/logo/baku-dark.svg" alt="Baku by Anomaly" width="128" link="https://anoma.ly/baku/" >}}
{{< /logo-row >}}
