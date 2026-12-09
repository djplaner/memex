"""
FILE: main.py
PURPOSE: Define macros using mkdocs-macros-plugin
"""

import datetime
from git import Repo

import pygal
from pygal.style import DarkStyle

from pprint import pprint,pformat
import sys

sys.path.append("/Users/davidjones/memex/util")

# import the eBird utility functions
from lib.observations import displayObservationsIndex, displayObservations, filterObservations, generateObservationDescription

from corpus import corpus
bubbles = corpus()



def retrieveBubbleCollection(bubbleType=""):
    """
    Retrieve a collection (list) of bubbles matching the bubbleType

    TODO
    - move to some sort of factory model to support different types, no assumption of types
    """

    #-- can't have empty region
    if bubbleType=="":
        return {}

    #-- get a list of work-history bubbles
    #regionWorkHistory = bubbles.get_bubble_by_type("work-history")
    bubbleCollection = bubbles.get_bubble_by_type(bubbleType)
    #-- filter by region, if region "" don't filter
    """if region:
        workHistory = []
        for bubble in regionWorkHistory:
            yaml = bubble.get('yaml', {})
            if not yaml:
                continue
            bubbleRegion = yaml.get('region', "unknown")
            #-- check if region is a list
            if isinstance(bubbleRegion, list):
                if region in bubbleRegion:
                    workHistory.append(bubble)
            elif region == "wood-duck-meadows" or bubbleRegion == region:
                workHistory.append(bubble)
    """

    # TODO, workHistory was used in the loop below. it's explicitly a list. What is bubbleCollection
    #-- convert the list of bubbles into a dict of dicts ordered on month and day.
    history = {}
    for bubble in bubbleCollection:
        yaml = bubble.get('yaml', "")
        if not yaml:
            continue
        dateStr = yaml.get('date', "")
        if not dateStr:
            continue
        region = yaml.get('region', "unknown")
        #-- convert dateStr to a datetime object
        date = datetime.datetime.strptime(dateStr, "%d-%m-%Y")
#        date = date.strftime("%Y-%m-%d")
        if date.year not in history:
            history[date.year] = {}
        if date.month not in history[date.year]:
            history[date.year][date.month] = {}
        if date.day not in history[date.year][date.month]:
            history[date.year][date.month][date.day] = {}
        history[date.year][date.month][date.day] = bubble

    return history

def getBubbleCollection(region="", view="workHistory"):
    """
    Generate a string showing a collection of bubbles of the same type. There may be different views for different collections.
    
    Views used
    - workHistory - a date based display
    - random collection - no dates

    TODO
    - move display generation into a view (factory) class and associated objects

    """

    #-- Extract the work history bubbles for the given region
    collection = retrieveBubbleCollection(region)

    ## TODO this is a very specific view, based on dates, need options

    if view=="workHistory":
        return generateWorkHistory( collection)
    else:
        return generateReverseOrder( collection, False )

def generateReverseOrder( collection, order=True ):
    """ 
    Return a string that shows collections in reverse date order unless order is False.
    No additional scaffolding
    """

    content = ""

    for year in sorted(collection.keys(), reverse=order):
        for month in sorted(collection[year].keys(), reverse=order):

            for day in sorted(collection[year][month].keys(), reverse=order):
                bubble = collection[year][month][day]
                yaml = bubble.get('yaml', {})
                title = ""
                dateStr = ""
                if yaml:
                    title = yaml.get('title', "")
                    dateStr = yaml.get('date', "")
                    if dateStr:
                        date = datetime.datetime.strptime(dateStr, "%d-%m-%Y")
                        ## dateStr == "<date> <Month> <Year>"
                        dateStr = f'**{date.strftime("%d %B %Y")}** - '

                content += f"## {title}\n\n"

#                content += f"{dateStr}{title}\n\n"
                ## - show content
                content += f"{bubble['content']}\n\n"

    if content == "":
        print(f"--------No information available. -- region '{collection}' --------")
        print(sorted(collection.keys(), reverse=True))
        print("------------")
        content = "No information available."

    return content


def generateWorkHistory( collection ):
    """
    Show collection from most recent down, gathered into sections based on relevant year and month

    ## Year

    ### Month

    {bubble}
    """

    content = ""

    for year in sorted(collection.keys(), reverse=True):
        content += f"### {year}\n\n"

        for month in sorted(collection[year].keys(), reverse=True):
            #-- convert numeric month into month name
            month_name = datetime.date(year, month, 1).strftime("%B")
            content += f"#### {month_name}, {year}\n"

            for day in sorted(collection[year][month].keys(), reverse=True):
                bubble = collection[year][month][day]
                yaml = bubble.get('yaml', {})
                title = ""
                dateStr = ""
                if yaml:
                    title = yaml.get('title', "")
                    dateStr = yaml.get('date', "")
                    if dateStr:
                        date = datetime.datetime.strptime(dateStr, "%d-%m-%Y")
                        ## dateStr == "<date> <Month> <Year>"
                        dateStr = f'**{date.strftime("%d %B %Y")}** - '

                content += f"{dateStr}{title}\n\n"
                ## - show content
                content += f"{bubble['content']}\n\n"

    if content == "":
        print(f"--------No work history available. -- region '{collection}' --------")
        print(sorted(collection.keys(), reverse=True))
        print("------------")
        content = "No work history available."

    return content

def calculateCommitsByYear( commits ):
    """
    Generate a dict of dicts showing the commits by year and month.
    
    {
        2025: {
            'January': [ <array of commits> ],
            'February': [ <array of commits> ],
            ...
        },
        2024: {
            'December': [ <array of images commits> ],
            ...
        }
    }
    """

    commitsByYear = {}

    for commit in commits:
        datetime_object = datetime.datetime.strptime(str(commit.committed_datetime), '%Y-%m-%d %H:%M:%S%z')
        year = datetime_object.year
        month = datetime_object.strftime('%B')

        if year not in commitsByYear:
            commitsByYear[year] = {}

        if month not in commitsByYear[year]:
            commitsByYear[year][month] = []

        commitsByYear[year][month].append(commit)


    return commitsByYear

def generateMonthByYearStats( year, commitsByYear, numCommits, numChanges ):
    """
    return a string with stats for commits by month for the given year.

    params:
        year: int - the year to generate stats for
        commitsByYear: dict - the dict of commits by year and month
        numCommits: int - the number of commits in the year
    """

    #-- if number of months with commits <= 1 return ""
    if len(commitsByYear[year]) <= 1: 
        return ""

    stats = f"""
??? info "Monthly change stats for {year}"

"""

    stats += f"""  
    ![](/memex/colophon/commitsByMonth_chart_{year}_{numChanges}.svg)

"""

    bar_chart = pygal.HorizontalBar(human_readable=True, style=DarkStyle, print_values=True)
    bar_chart.title = f"# of commits by month for {year}"

    for month in [ 'December', 'November', 'October', 'September', 'August', 'July', 'June', 'May', 'April', 'March', 'February', 'January' ]:
        numCommits = len(commitsByYear[year][month]) if month in commitsByYear[year] else 0
        bar_chart.add(month, numCommits)

    bar_chart.render_to_file(f'docs/colophon/commitsByMonth_chart_{year}_{numChanges}.svg')    


    return stats

def generateByYearStats( commitsByYear, numChanges ):
    """
    Generate a string with stats for commits by year.

    params:
        commitsByYear: dict - the dict of commits by year and month
    """

    stats = """??? info "Yearly change stats"

"""

    #-- if number of years == 1 show nothing
    if len(commitsByYear) == 1:
        return ""

    stats += f"""
    ![](/memex/colophon/commitsByYear_chart_{numChanges}.svg)

"""

#    for year in sorted(commitsByYear.keys(), reverse=True):
#        numCommits = sum(len(month) for month in commitsByYear[year].values())
#
#        stats += f"     | {year} | {numCommits} |\n"

#    stats += "\n\n"

    bar_chart = pygal.HorizontalBar( human_readable=True, style=DarkStyle, print_values=True )
    bar_chart.title = "# of commits by year"
    for year in sorted(commitsByYear.keys(), reverse=True):
        numCommits = sum(len(month) for month in commitsByYear[year].values())
        bar_chart.add(str(year), numCommits)

    bar_chart.render_to_file(f'docs/colophon/commitsByYear_chart_{numChanges}.svg')    

    return stats

def getRecentChangesTimeline( numChanges : int = -1) :
    """
    Get the last X changes to the current git repo, convert them into a timeline and return.
    If numChanges is -1, return all changes.

    Timeline is implemented via Markdown headings

    ## 2025 - (<x> changes)

    ### June, 2025 (<y> changes)

    :calendar: <commit datetime>
    <commit message>

    :calendar: <commit datetime>
    <commit message>
    """

    REPO_DIR = "/Users/davidjones/memex"
    repo = Repo(REPO_DIR)

    if numChanges == -1:
        prev_commits = list(repo.iter_commits('master'))
    else:
        prev_commits = list(repo.iter_commits('master', max_count=numChanges))

    commitsByYear = calculateCommitsByYear( prev_commits )

    changes = generateByYearStats( commitsByYear, numChanges )

    for year in sorted(commitsByYear.keys(), reverse=True):
        numCommits = sum(len(month) for month in commitsByYear[year].values())
        changes += f"### {year} - ({numCommits} changes)\n\n"
        changes += generateMonthByYearStats(year, commitsByYear, numCommits, numChanges)

        for month in [ 'December', 'November', 'October', 'September', 'August', 'July', 'June', 'May', 'April', 'March', 'February', 'January' ]:
            if month in commitsByYear[year]:
                numCommits = len(commitsByYear[year][month])
                changes += f"#### {month}, {year} - ({numCommits} changes)\n\n"

                changes += "<div class=\"grid cards\" markdown>\n\n"

                for commit in commitsByYear[year][month]:
                    datetime_object = datetime.datetime.strptime(str(commit.committed_datetime), '%Y-%m-%d %H:%M:%S%z')
                    dateStr = datetime_object.strftime('%a %-d %b, %Y %-I:%M%p')

                    #-- replace all \n in commit.message with <br>
                    commit.message = commit.message.replace("\n", "<br>" )

                    changes += f"""
-   📅 {dateStr}

    ---

    {commit.message}

"""

                changes += "</div>\n\n"
                    
    return changes

def getRecentChanges( numChanges : int ):
    """
    Get the last X changes to the current git repo, convert them into formatted markdown and return.
    """

    REPO_DIR = "/Users/davidjones/memex"
    MARKDOWN_TEMPLATE = "| {DATE} | {MESSAGE} |\n"

    repo = Repo(REPO_DIR)

    prev_commits = list(repo.iter_commits('master', max_count=numChanges))

    changes = """| When | Change |
| --- | --- |
"""

    for commit in prev_commits:
        datetime_object = datetime.datetime.strptime(str(commit.committed_datetime), '%Y-%m-%d %H:%M:%S%z')
        dateStr = datetime_object.strftime('%a %-d %b, %Y %-I:%M%p')

        #-- replace all \n in commit.message with <br>
        commit.message = commit.message.replace("\n", "<br>" )

        changes += MARKDOWN_TEMPLATE.format(MESSAGE=commit.message, DATE=dateStr, AUTHOR=commit.author)

    return changes

def getBubbleTypes():
    """
    Return a markdown table showing all bubble types in the corpus with counts ordered by descending order on count.
    """
    
    bubbleTypes = bubbles.get_bubble_type_count()

    #-- generate a list of tuples (bubbleType, count)
    bubbleTypeCounts = []
    totalBubbles = 0
    for btype in bubbleTypes:
        bubbleTypeCounts.append( (btype, len(bubbleTypes[btype])) )
        totalBubbles += len(bubbleTypes[btype])

    #-- sort the list by count in descending order
    bubbleTypeCounts.sort( key=lambda x: x[1], reverse=True )

    content = """| Bubble Type | Count |
| --- | --- |
"""

    for btype, count in bubbleTypeCounts:
        percent = round( ( 100 / totalBubbles ) * count, 1 )
        content += f"| {btype} | {count} ({percent}%) |\n"

    return content

def define_env(env):
    """
    Define the macros for use in markdown files
    """

    @env.macro
    def bubbleCollection( region: str = "", view: str = "workHistory" ):
        """
        Get the work history for a specific region.
        """
        return getBubbleCollection( region, view )

    @env.macro
    def recentChanges( numChanges : int = 5 ):
        """
        Get the last X changes to the current git repo, convert them into formatted markdown and return.
        """
        return getRecentChanges( numChanges )

    @env.macro
    def recentChangesTimeline( numChanges : int = -1 ):
        """
        Generate a timeline of the last numChanges changes to the current git repo.
        By default, will show all changes.
        """
        return getRecentChangesTimeline( numChanges )

    @env.macro
    def formatStringDate( strDate : str ):
        """
        Given a string date in the format YYYY-MM-DD HH:MM:SS, convert it to a datetime object
        and return it in the format 'dd MMM YYYY'
        """
        datetime_object = datetime.datetime.strptime(strDate, '%Y-%m-%d %H:%M:%S')
        return datetime_object.strftime('%d %b %Y')

    @env.macro
    def blogStats():
        """
        Placeholder function for use in draft blog posts. Actual blog stats is implemented on the blog site.
        """

        return "{{ blogStats()}}"

    @env.macro
    def showBubbleTypes():
        """
        Show all bubble types in the corpus with counts.
        """

        return getBubbleTypes()

    @env.macro
    def obsevations( **kwargs ):
        """
        Placeholder function for use in observation listing. Actual observation listing is implemented via the observations plugin.

        Example usage:

        ` {{ observations( subject: 'black-swan') }} `
        """

        subject = kwargs.get('subject', "")
        observation_type = kwargs.get('observation-type', "")
        plant_type = kwargs.get('plant-type', "")

        params = []
        if subject:
            params.append( f"subject: '{subject}'" )
        if observation_type:
            params.append( f"observation-type: '{observation_type}'" )
        if plant_type:
            params.append( f"plant-type: '{plant_type}'" )

        paramStr = ", ".join( params )

        return f" show list of observations for {paramStr} "

#        return f"{{{{ observations( {paramStr} ) }}}}"

    @env.macro
    def observationsIndex( params: dict ): 
        """
        Placeholder function for use in observation listing index. Actual observation listing index is implemented via the observations plugin.

        Parameters:
            params : dict - a dict of parameters to pass to the observationsIndex plugin

        Example usage:

        ` {{ observationsIndex( observation-type: 'bird') }} `
        """

        observations = filterObservations( bubbles, params )

        #-- based on params, call a different view
        return displayObservationsIndex( observations, params )

    @env.macro
    def observations( params : dict ):
        """
        Retrieve observations matching the given parameters.

        params: dict - a dict of parameters to filter observations by

        Returns:
            list - a list of observation bubbles matching the parameters
        """

        observations = filterObservations( bubbles, params )
#        numObservations = len(observations)

        return displayObservations( observations, params )

    @env.macro 
    def observationDescription( param : dict ):
        """
        Given params that specify the id for an observation, display a relevant description of that observation.
        
        If more than one or no matching observation, then return an error message.

        Example usage:

        ` {{ observationDescription( { id: '<id>' } ) }} `
        """

#        pprint(param, indent = 4)
#        input("observationDescription: Press Enter to continue...")
        if 'id' not in param:
            return("observationDescription: 'id' parameter is required.")

        observation = filterObservations( bubbles, { 'id': param.get('id', '') } )

#        input(f"observationDescription: observation filter returned {len(observation)} results for id '{param.get('id', '')}'.")

        if len(observation) == 0:
            return(f"observationDescription: No observation found with id '{param.get('id', '')}'.")
        elif len(observation) > 1:
            return(f"observationDescription: Multiple observations found with id '{param.get('id', '')}'.")

        return generateObservationDescription(observation)
