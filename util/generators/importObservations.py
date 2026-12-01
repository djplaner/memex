"""
importObservations.py

Read data files from external sources (eBird and iNaturalist) and create observations as individual markdown files. Separating out the subject of the observation (bird, plant)

Input:
- eBird
    - eBird CSV file located with path ~/memex_data/ebird.csv
    - images with filenames matching eBird sessionIds  
    ~/assets/memex/sense/birdwatching/images/<speciesName>/<sessionId>(_<count>).jpeg
- iNaturalist
    - CSV file ~/memex_data/iNaturalist.csv

iNaturalist and eBird code handled by separate libraries

Output:
- Observations are placed into ~/memex/docs/sense/Observations/<subject-type>/<commonName>/<uniqueId>.md

Connections:
- indexed by ~/memex/docs/sense/Observations/<subject-type>-life-list.md via a macro


Checks:
- Are there any images related to the session
- Is there a page for the bird - if not create it

Output:
- Markdown files in ~/memex/docs/sense/Observations/bird-observations/<species>-<sessionId>.md
- Content example below
- Markdown file for bird species if not already present in
    ~/memex/docs/sense/birdwatching/


"""

import sys
import re

sys.path.append("/Users/davidjones/memex/util")
from pathlib import Path
from pprint import pprint

from lib.eBird import importeBird
from lib.iNaturalist import importiNaturalist
from lib.observations import filterObservations, displayObservationsIndex, generateLifeListStats
from corpus import corpus

HOME_FOLDER="/Users/davidjones"
LIFE_LIST_DETAILS = {
    'plant': {
        'path': Path(f"{HOME_FOLDER}/memex/docs/sense/Observations/plant-life-list.md"),
        'title': "Plant life list"
    },
    'bird': {
        'path': Path(f"{HOME_FOLDER}/memex/docs/sense/Observations/bird-life-list.md"),
        'title': "Bird life list"
    },
    'other-fauna': {
        'path': Path(f"{HOME_FOLDER}/memex/docs/sense/Observations/other-fauna-life-list.md"),
        'title': "Other-Fauna life list"
    }
}

def mergeEBirdAndINatObservations(eBirdBirds, iNatBirds):
    """
    Merge eBird and iNaturalist bird observations into a dict keyed on species name
    with the values


    :param eBirdBirds: DataFrame
        DataFrame containing eBird bird observations
    :param iNatBirds: DataFrame
        DataFrame containing iNaturalist bird observations
    :return: DataFrame
        DataFrame containing merged bird observations
    """
    import pandas as pd

    #-- concatenate the two dataframes
    birdObservations = pd.concat([eBirdBirds, iNatBirds], ignore_index=True)

    #-- sort by date observed
    birdObservations = birdObservations.sort_values(by=['date_observed'], ascending=False)

    #-- generate observation markdown files
    from lib.eBird import generateEBirdObservationMDs
    from lib.iNaturalist import generateiNatObservationMDs

    generateEBirdObservationMDs(eBirdBirds)
    generateiNatObservationMDs(iNatBirds)

    return birdObservations

def generateStatsMarkdown( lifeListStats ):
    """
    Given a dict with stats (see following) return a Markdown string 
     {
            numObservations: <count>,
            numSpecies: <count>,
            firstObservation: <date-str>????,
            lastObservation: <date-str>
    }

    """

    # check for 0 observations
    if lifeListStats["numObservations"]==0:
        return """No observations to date."""

    # generate statistics
    markdown = f"""| Statistic | Value |
| --- | --- |
| # Species / # Observations | {lifeListStats["numSpecies"]} / {lifeListStats["numObservations"]} ({round( lifeListStats["numObservations"]/lifeListStats["numSpecies"], 1)} observations/species) |
| First observation | {lifeListStats["firstDate"]} |
| Last observation | {lifeListStats["lastDate"]}  |
"""

    return markdown

    

def replaceListForLifeLists():
    """
    Generate the life lists for all of the LIFE_LIST_PATHS 
    - extract all the observations for each species type from the markdown files (bubbles)
    - extract and display statistics from those observations
    - generate a list (table) of those observations
    """

    #-- get all the memex bubbles
    bubbles = corpus()

    #-- generate life lists for each species type
    for species in LIFE_LIST_DETAILS.keys():
        ##-- generate markdown for life list for <species>
        observations = filterObservations( bubbles, { "observation-type": species } )
#        input(f" # {species} observations = {len(observations)} >>")
        ## TODO generate new linkDefs and add them to the bubble linkDefs
        # - displayObservationsIndex will return a tuple [ markdown, linkDefs]
        # - linkDefs will need to be merged into existing linkDefs for the bubble
        [ lifeListMarkdown, lifeListLinkDefs ] = displayObservationsIndex( observations, { 'observation-type': species} )
        lifeListStats = generateLifeListStats( observations )
        observationMd = generateStatsMarkdown( lifeListStats )

        ##-- update the life list file by replacing the life list markdown
        lifeListBubble = bubbles.get_bubbles_by_frontmatter( { "title": LIFE_LIST_DETAILS[species]['title'] } )
        if len(lifeListBubble) == 0:
            print(f"No bubble found for {LIFE_LIST_DETAILS[species]['title']}")
            continue
        #-- update the life list markdown (in lifeListBubble[0]) replacing anything between
        #     <!-- observations(species) -->
        #     <!-- /observation -->
        #  with lifeListMarkdown

        observationContent = f"""<!-- observations() -->

{observationMd}

{lifeListMarkdown}

<!-- /observations -->"""
        observationRe = re.compile(r"<!-- observations\(\) -->.*<!-- \/observations -->", flags=re.DOTALL)

        #-- update the string
        lifeListBubble[0]['content'] = observationRe.sub( observationContent, lifeListBubble[0]['content'], count=1) 

        # **TODO** Do I need to (probably yes) add information to the linkDefs for the bubble for all
        # the links that have just been added in lifeListMarkdown ???

        #-- save the updated lifeListBubble[0]
        bubbles.saveBubble( lifeListBubble[0] )

        #-- need to add linkdefs (probably - without removing existing)
        # linkDefs are stored in the bubble's dictionary's linkDefs key. It's a dict keyed on
        # the full path  - going to be hard to update

if __name__ == "__main__":

    # import eBird observations and generate any new observations and species pages required
    importeBird()
    # import iNaturalist observations and generate any new observations and species pages required
    importiNaturalist()

    # update the list list files based on bubble contents 
    #   ignore data imported from CSV files, rely just on bubble contents
    replaceListForLifeLists()

