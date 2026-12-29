"""
Test harness to test generating list of observations for a species page
"""

from pprint import pprint
import sys

sys.path.append("/Users/davidjones/memex/util")

# import the eBird utility functions
from lib.observations import displayObservationsIndex, displayObservations, filterObservations, generateObservationDescription
from corpus import corpus


if __name__ == "__main__":
#    test_work_history()

    #-- get all the bubbles
    bubbles = corpus()

    print(f"Got {len(bubbles)} bubbles")

    #-- just get the observations required
    params = {  "subject": "eastern-yellow-robin"  }
    #params = {  "subject": "double-barred-finch"  }
    observations = filterObservations( bubbles, params )
    print(f"Got {len(observations)} observations")

    #-- display those observations
    display = displayObservations( observations, params )

    print(display)