---
title: Wood Duck observations
type: note
tags:
    - colophon
    - computational-components
description: Computational component to gather observations of animals, birds, insects, etc and weave and augment that information on this site.
---

!!! info "Current status"

    **11 Nov 2026** Initial version finally fully working. Still much to do to make it "nice"

    Still working on enabling eBird observations and species observation pages to be updatable (manually and auto) - and not using macros.


??? note "Current To do"

    1. [ ] Individual observations can be updated both manually and automatically 

       - Automatically - as changes happen to host observations (e.g. iNaturalist observation has new data)
       - Manually - via an edit to the observation page through Foam
       - [x] iNaturalist observations
       - [ ] eBird

    2. [ ] Move species pages away from using macros (work done in `importObservations.py`) but allowing auto and manual updating.

            

??? note "Further ideas"

    3. [ ] Consider putting observation bubbles back in graphs - link back to species pages

        - Should species page when displaying observations link to the observation page??

    4. [ ] Auto add images to frontmatter (e.g. the first/last one)

    2. Refinements to individual observation pages

       - [x] remove from title "iNaturalist|eBird observation"
       - [x] change plant life list title to Plant life list - check other life lists
       - [ ] [[rhodosphaera]] - is a genus, not a species. Need to see if we can get specific - esp. with H&K's deep yellowwood

    3. Thinking about the nice to haves

       - [x] iNaturalist pages that include confirmation counts
       - [x] Turn off life list generator and update documentation 
       - [ ] Need to look into merging old plants that don't have observations, but have entries in the plants folder - adding observation macros to the bottom of each page
       - [ ] Ditto for the link to `individual-plants` and how [[individual-plants]] links with the species

           - individual plants arranged by zones
           - ways to link plant observations to zones
       - [ ] update species pages to include scientific name (in brackets)

    4. Replace/modify photo existing scripts to create observations with photos

       - [ ] `addBirdPhoto` 
       - [ ] `addPlantPhoto` 
       - [ ] Figure out whether to use the `add<Observation>` scripts to create observations for existing photos - or leave as is (probably leave)

    5. Future work

       - refining the life lists;

         - Provide summary statistics of the various life lists (not just a long list)
         - Group lists into different categories (e.g. invasive, native, trees, shrubs etc)

       - refining the species and observation pages

         - have both be (safely) updatable, both from the original observation data source and via local Foam edits
         - refine the observation data added to the page and how it is presented.
         - figure out if the observation pages should include backlinks to species page (and if they should appear in the network graph)
         - individual observation pages should use [[open-graph-per-page]]



## Purpose

With an interest in [[regeneration]] of the [[wood-duck-meadows]] ecosystem comes the desire to make and track various observations about the flora and fauna that inhabit the area. Plus there's the whole [[birding]] thing as well. There are some good tools for that (more details below). However, beyond simply making and recording these observations (what what amount to) external social networks I want to "own" and use some of those observations for my own purposes. I want to computationally [[gather-weave-augment|gather, weave, and augment]] this data into to my [[digital-garden]]. 

Currently, this includes the generation of

1. [life lists](https://en.wikipedia.org/wiki/Life_list) (e.g. [[bird-life-list]], [[plant-life-list]], and [[other-fauna-life-list]]) which list all the relevant species including links to species pages and some details about the observations.
2. Species pages (e.g. [[australasian-grebe]], [[brachychiton-rupestris]], [[eastern-yellow-robin]]) including background information and summaries of all the observations.
3. Observation pages (e.g. [[S191595567|observation]] of an Australian Ibis), but not typically viewed directly (yet).

## How it works

Import observations from eBird and iNaturalist using `importObservations.py`. Each observation source has its own method for creating bubbles for

- Individual observations - provides a summary of data from the external source.

    - iNaturalist (e.g. [[305696115]]) - will update observation data within `observation()` section if already existing
    - eBird (e.g. [[S241378166]])- will not update content **TODO** allow eBird to support manual editing of observations

- Individual species (e.g. [[eastern-yellow-robin]]) - shows information for all observations (with most recent first) for each species for which there are observations. Currently using a macro. **TODO** move this into `importObservations.py`

Once all the observation data is imported, `importObservation.py` generates three life lists ([[bird-life-list]], [[plant-life-list]], [[other-fauna-life-list]]). These life lists include wrappers that define which part of the bubble `importObservations.py` will modify.



## Usage

??? note "A reminder for self - how to do this"

    Included here only to help me remember how if I get out of the habit.


1. Download latest observation data from external sources ([iNaturalist](https://www.inaturalist.org), [eBird](https://ebird.org)) into `~/memex_data`

    Yep, it's manual. A couple of CSV files: `ebirdData.csv` and `iNaturalist.csv`

2. Run the `importObservations` script within Memex

    `python util/generators/importObservations.py`

3. If required, edit and publish with Foam

    - Make additional edits using VsCode and Foam
    - Publish as normal

## Conceptual Design

Built on [[bubbles-as-objects]] practice.


Requirements

- [[bird-life-list]] 

    Display a list of all the bird observations I've made ` \{\{ observationsIndex( observation-type: 'bird') \}\} `

- Display content of all bird observations of Black Swans - e.g. [[black-swan]]

- **TODO** Display all list of trees (or other groupings) that have been observed

    ` \{\{ observationsIndex( observation-type: 'plant', plant-type: 'tree') \}\} `



## Completed work

1. [x] Update importObservations.py to add table of observations to plant-life-list (as initial test case)

    1. [x] Trying to save the updated file 
        
    2. [x] Will need (probably) to add link data to linkDefs (currently working because I'm manually saving the life list files after the Python code updates - Foam is updating linkDefs)

2. [x] [[eastern-yellow-robin]] observation date orders are wonky (mix of iNaturalist and eBird)

    See [[fix-observation-reverse-date]]

3. [x] Support updating of iNaturalist observation pages (e.g. as status changes)

    - iNaturalist observations can be updated, need to check existing observation markdowns and update as necessary 
    - compare existing frontmatter with new and update as necessary from iNaturalist, don't update if frontmatter new

4. [x] Add some statistics before the tables on the life lists

        - See [[observation-stats]]




[//begin]: # "Autogenerated link references for markdown compatibility"
[regeneration]: ../sense/landscape-garden/regeneration "Bush regeneration (Wood duck meadows)"
[wood-duck-meadows]: ../sense/landscape-garden/wood-duck-meadows "Wood duck meadows"
[birding]: ../sense/birdwatching/birding "Birding"
[gather-weave-augment|gather, weave, and augment]: ../sense/CASA/gwa/gather-weave-augment "Gather, Weave, Augment"
[digital-garden]: ../sense/computing/digital-garden "Digital Garden"
[bird-life-list]: ../sense/Observations/bird-life-list "Bird life list"
[plant-life-list]: ../sense/Observations/plant-life-list "Plant life list"
[other-fauna-life-list]: ../sense/Observations/other-fauna-life-list "Other-Fauna life list"
[australasian-grebe]: ../sense/birdwatching/bird-species/australasian-grebe "Australasian Grebe"
[brachychiton-rupestris]: ../sense/landscape-garden/plants/brachychiton-rupestris "Brachychiton rupestris (Queensland Bottle Tree)"
[eastern-yellow-robin]: ../sense/birdwatching/bird-species/eastern-yellow-robin "Eastern Yellow Robin"
[S191595567|observation]: ../sense/Observations/bird-observations/australianIbis/S191595567 "Australian Ibis (Threskiornis molucca) - 2024-03-21"
[305696115]: ../sense/Observations/bird-observations/easternYellowRobin/305696115 "Eastern Yellow Robin (Eopsaltria australis) - 10:19 AM Monday, 11 August 2025"
[S241378166]: ../sense/Observations/bird-observations/easternYellowRobin/S241378166 "Eastern Yellow Robin (Eopsaltria australis) - 2025-05-23"
[bubbles-as-objects]: bubbles-as-objects "Bubbles as objects"
[black-swan]: ../sense/birdwatching/bird-species/black-swan "Black Swan"
[fix-observation-reverse-date]: ../seek/journal/development/fix-observation-reverse-date "Fix observation reverse date"
[//end]: # "Autogenerated link references"