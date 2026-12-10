What inspired this project? 

Over the years, I've discovered that my family has a relatively low tolerance for hot climates.

My husband and I met in Tennessee, in the southern United States, where we eventually married and lived for a couple of years. We quickly discovered that the combination of heat and humidity wasn't for us. We then moved approximately 3,218 kilometres northwest to Idaho, where we spent the next six years. Although the climate was very different, we eventually found that the summers were still too hot for our liking, while the overall lack of precipitation often left us feeling that the environment was too dry.

The hot, dry conditions also made it difficult for us to enjoy spending time outdoors, which had an impact on our overall well-being.

When it came time to plan our next move, climate became a much bigger factor in our decision-making process. Since moving to Norway, I've enjoyed seeing how much more my husband and son seem to enjoy the outdoors. While the Norwegian summers can still be a little warmer than we'd prefer, the heat is generally more tolerable, and we're much happier spending time outdoors.

Having now experienced three very different climates, I began to wonder... What exactly are the differences between these places? How do they compare with one another, and how do the climates of other places we've considered visiting or moving to measure up against what we know our family enjoys?

That curiosity became the inspiration for this project.
	
	 
What this project explores.

This project compares 24 cities across 13 countries over a five year period (2021-2025).
I'm exploring how well their weather patterns align with my family's preferences.
I'm hoping to make this data interesting to others who are also curious about climates around the world.

The cities that I selected meet one or more of these criteria:

1. A place we have lived.
2. A place we either have or wanted to visit.
3. A place we have considered moving to.

The 24 cities included: Amsterdam, Netherlands. Athens, Greece. Berlin, Germany. Boise, Idaho, USA. Bozeman, Montana, USA. Buffalo, New York, USA. Burlington, Vermont, USA.
 Denver, Colorado, USA. Dublin, Ireland. Edinburgh, Scotland. Florence, Italy. Helsinki, Finland. Luxembourg, Luxembourg.
 Milwaukee, Wisconsin, USA. Monterrey, Mexico. Nashville, Tennessee, USA. Oslo, Norway. Portland, Maine, USA. Portland, Oregon, USA.
 Reykjavik, Iceland. San Francisco, California, USA. Seattle, Washington, USA. Stockholm, Sweden. Trondheim, Norway.

What climate conditions matter most to my family?

1. Family-defined hot days: 22℃ and above.
2. Family-defined comfort range of 7℃-21℃.
3. Precipitation. A preference for moderate precipitation. Not too wet in such a short period of time such as in TN, USA and not too dry for too long a period of time such as in ID, USA.
4. Snowfall. A preference for snow during winter months.

These four points are based on personal preference.

I hope this project will be interesting, informative, and amusing for anyone who is curious about exploring and learning about different climates around the world.


Data sources.

For this project I use two datasets from the Copernicus Climate Data Store, both based on the ERA5 data.

1. The ERA5 hourly time_series data on single levels from 1940 to present. Link: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels-timeseries?tab=overview

From there I collected the variables:

2m temperature. This parameter is the temperature of air at 2m above the surface of land, sea or inland waters.

Total cloud cover. This parameter is the proportion of a grid box covered by cloud. 

Total cloud cover is a single level field calculated from the cloud occurring at different model levels through the atmosphere.

Total precipitation.
This parameter is the accumulated liquid and frozen water, comprising rain and snow, that falls to the Earth's surface. The hourly precipitation represents accumulation over the preceding hour. 
Collection details:

Temporal resolution: Hourly.
Period: 1 January 2021 - 31 December 2025.
Locations: 24 cities across 13 countries.
Location selected: Nearest ERA5 grid point to each city's coordinates.
	

2. The ERA5 post-processed daily statistics on single levels from 1940 to present. Link: https://cds.climate.copernicus.eu/datasets/derived-era5-single-levels-daily-statistics?tab=overview

Variables collected: 
	
Snowfall. Measured Unit: Meters of water equivalent. This parameter is the accumulated snow that falls to the Earth's surface.

Collection details: 

Temporal resolution: Daily.
Period: 1 January 2021 - 31 December 2025.
Locations: The same 24 cities across 13 countries.
Location selected: Nearest ERA5 grid point to each city's coordinates.
Important note: Snowfall has one daily total, which is repeated across all 24 hourly records for the same date when the datasets are merged.
