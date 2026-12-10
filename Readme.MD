# Mapping Energy Consumption, Socioeconomic, and Crime Patterns Across Chicago Community Areas
# *An Integrated Analysis of Urban Communities*

## Sharanya Gupta, Jasmitha Kantheti, Avanti Singh, Anjana Yaramaka

### Summary

This project investigates relationships among energy consumption, crime, and socioeconomic conditions across Chicago’s 77 community areas by integrating publicly available datasets. Urban neighborhoods experience different environmental, economic, and social conditions, and examining these factors together provides a broader understanding of how community characteristics vary across a city. Rather than considering energy use, reported crime, and poverty separately, this project brings them into a shared geographic framework. The goal is to identify spatial patterns and explore whether neighborhood poverty is associated with building energy use and reported crime.

Three primary datasets were incorporated into the analysis. The first, Chicago Energy Benchmarking, provides building-level information about energy performance, including Site Energy Use Intensity (Site EUI), measured in kBtu per square foot. Energy records were filtered and cleaned before being aggregated by community area to calculate average Site EUI. The second dataset contains reported crime incidents in Chicago. These records were cleaned and organized geographically so incidents could be summarized by community area. Crime counts describe the number of reported incidents, while crime density standardizes those counts by geographic area, allowing comparisons across community areas of different sizes. The third dataset uses American Community Survey (ACS) estimates to examine poverty. ACS data are organized by census tract rather than community area, so geographic processing was needed to associate tract-level poverty information with community areas.

Each dataset was prepared separately before integration. Energy records were grouped by community area to calculate average Site EUI. Crime incidents were assigned to community areas and aggregated to produce crime counts and crime density. For the socioeconomic component, census tract poverty estimates were spatially connected to community areas and aggregated into community-area measures. This established community area as the common geographic unit across all three sources. The resulting measures were combined into one geospatial dataset, allowing comparisons within consistent neighborhood boundaries.

The final integrated dataset contains 77 observations, one for each Chicago community area. Its variables include crime count, crime density, average Site EUI, the population below the poverty level, the poverty universe, and poverty rate. The dataset supported maps showing the geographic distribution of crime density, energy use, and poverty. It was also used to examine pairwise relationships among energy consumption, crime density, and poverty rates through correlation analysis and linear regression.

Overall, the analysis identified a weak positive relationship between poverty rate and crime density. The relationships between poverty and energy use, and between energy use and crime density, were not statistically significant. These results indicate that the three measures do not necessarily vary together across Chicago community areas; patterns in one measure should not be assumed to predict patterns in another. The findings describe associations in the analyzed data and do not establish that one neighborhood characteristic causes another. The project demonstrates the value of integrating public datasets with original geographic units into a shared framework. It also illustrates how maps and statistical analysis can be used together to explore neighborhood-level patterns and provide a starting point for further investigation of urban conditions across Chicago.

### Data Profile 

#### Dataset Overviews

##### Energy

The Chicago Energy Benchmarking dataset was obtained from the City of Chicago Data Portal. It is maintained by the City of Chicago Sustainability Program and contains publicly available energy benchmarking information for properties covered by Chicago's Building Energy Use Benchmarking Ordinance.

The dataset provides information about the energy performance of properties throughout Chicago. It includes energy consumption measurements, property characteristics, and greenhouse gas emissions information. For this project, Site Energy Use Intensity (Site EUI) was selected as the primary energy metric. Site EUI measures the amount of energy consumed by a property relative to its floor area and is reported in thousands of British thermal units per square foot (kBtu/sq ft). This measurement allows energy consumption to be compared across properties of different sizes.

The original dataset was downloaded from the City of Chicago Data Portal in CSV format using the portal's export functionality and loaded into Python using the pandas library. The original export contained 28,329 records and 30 variables. A separate CSV file was then filtered to include reporting years 2019-2023 for the project analysis. The filtered dataset used in the latest analysis notebook contains 12,870 records and 30 variables.

The dataset covers properties located throughout Chicago, Illinois. Geographic information includes property addresses, ZIP codes, community area designations, and latitude and longitude coordinates. However, the dataset does not represent every building in Chicago as it focuses on properties covered by the city's energy benchmarking ordinance.

Several variables were particularly relevant to this project. The “Data Year” variable identifies the reporting year, while “Community Area” provides the geographic identifier used to connect energy records to Chicago's 77 community areas. The “Site EUI (kBtu/sq ft)” variable was used to measure building energy performance. Additional property information, including “ID”, “Primary Property Type”, and “Gross Floor Area - Buildings (sq ft)”, provides context about the individual properties represented in the dataset. For the analysis, Site EUI values were converted to numeric format, records with missing community area or Site EUI values were excluded, and the remaining observations were grouped by community area to calculate average Site EUI.

The dataset is publicly accessible through the City of Chicago Data Portal and can be downloaded without a special application or institutional account. It was obtained directly from the portal as a CSV file and stored locally for analysis. Although the dataset is publicly available, the portal lists its licensing information as "See Terms of Use" rather than assigning a specific open-data license. Users accessing, reproducing, or redistributing the data should follow the City of Chicago's published Terms of Use.

##### Community

The community dataset is the U.S.Census Bureau’s 2023 American Community Survey (ACS) 5-year Detailed Table B17001, “Poverty Status in the Past 12 Months by Sex by Age”. 
It reports estimates of the population below and at or above the poverty level, with further breakdowns by sex and age. The 5-year estimates combine survey responses collected from 2019 through 2023, so they provide small-area estimates over a multiyear period rather than just a snapshot from one year. 

The raw table consists of geographic identifiers and names, estimates, and even margins of error for the table’s categories. The project’s cleaned file, “poverty_tracts_clean.csv”, is intended to supply tract-level community information that can be joined with the project’s energy and crime data. The ACS data provides socioeconomic context; for instance, poverty might be related to both energy use and crime, so this can help the team to evaluate whether observed patterns continue to persist when community conditions are taken into consideration. It does not directly measure energy consumption or crime. 

The ACS table is available through data.census.gov. The team selected Chicago, Illinois, and downloaded the table as a ZIP file that contains data CSV, a column-metadata CSV, and a table-notes text file. The downloaded source file is stored under data/raw/acs_2023/; the cleaned output is stored under data/processed/acs_2023/poverty_tracts_clean.csv. The repository also contains poverty_missing_values.csv, which contains all the missing values after the cleaning process. 

The ACS table contains aggregated geographic statistics, not individual records. Cite the Census Bureau as the source and avoid interpreting tract-level relations as facts about every person included in it. Poverty rates can describe economic conditions, but they should not be used to label communities as inherently criminal or to imply that poverty causes people to indulge in criminal activities. The project should discuss associations carefully and acknowledge other possible explanations as well. 

##### Crime

The third dataset selected for the project is Crimes – 2001 to Present from the City of Chicago Data Portal and maintained by the Chicago Police Department. The dataset contains approximately 8.69 million records and 22 variables as of December 6, 2026. It provides information about reported crime incidents, including incident dates, crime classifications, and geographic information. Relevant variables include ID, Date, Primary Type, Description, Year, and Community Area. These fields allowed us to examine how reported crime patterns vary across neighborhoods and compare those patterns with building energy performance and socioeconomic characteristics. The dataset covers crimes that are updated daily from 2001 to the present and covers the city of Chicago, including its 77 community areas. The original file format is CSV, but it is also available in JSON, XML, XLSX, KML, KMZ, and shapefile formats. The Crimes by date dataset was obtained from the City of Chicago Data Portal and downloaded directly in CSV format using the portal’s export functionality. An alternative method of accessing the dataset is through the Socrata Open Data API (SODA), which allows users to programmatically retrieve, filter, and select relevant records in JSON or CSV format. The original dataset is publicly available and free to access without registration under the City of Chicago Data Portal’s Terms of Use and is free to access for academic research. Users must respect privacy restrictions, including the prohibition against identifying exact incident addresses, and acknowledge the limitations of the reported crime data. Access and redistribution are subject to the City of Chicago’s Terms of Use. To protect individual privacy, incident addresses are anonymized at the block level, and users are prohibited from attempting to identify exact incident locations. The cleaned crime dataset can be found within the main branch of DataEthics_Final Project under the crime_cleaned box link within GitHub. The analysis will focus on reported crime patterns and will account for differences in neighborhood population when comparing crime rates across community areas.

#### Dataset Integration
The crime, energy consumption, and poverty datasets were combined to analyze the relationships between socioeconomic conditions, crime density, and energy use across Chicago. Integrating these datasets allows for the identification of geographic patterns, examination of correlations, and assessment of whether communities with similar poverty rates also experience similar crime densities and energy consumption patterns. Chicago's 77 community areas were selected as the geographic unit of analysis because the original datasets had different levels of geographic granularity. The crime dataset contained individual crime incidents, the energy dataset contained individual building reports, and the ACS poverty dataset contained census tract-level information. To ensure consistency, each dataset was aggregated to the community area level before integration. Crime density was calculated by dividing the total number of reported crimes by the geographic area in square kilometers, energy intensity was calculated by averaging the Site Energy Use Intensity (EUI) of reporting buildings, and poverty rates were calculated by dividing the total population below the poverty line by the population evaluated for poverty status and multiplying by 100. Different linkage keys were used to connect the datasets. The crime dataset was connected to the geographic boundaries using community area identification numbers, while the energy dataset was connected using community area names. Community area names were standardized by converting them to uppercase and removing unnecessary spaces to ensure consistent matching. Since the ACS poverty dataset was organized by census tract rather than community area, a spatial integration approach was required. The ACS data was first merged with census tract geographic boundaries using the GEOID identifier. Both geographic datasets were converted to the same coordinate reference system, and representative points were generated for each census tract. A spatial join was then performed to determine which community area contained each representative point. The poverty population counts were subsequently aggregated by community area to calculate the overall poverty rate. Finally, the three aggregated datasets were combined through exact joins using standardized community area names. The resulting integrated dataset is structured to contain 77 rows and 10 columns, with each row representing a Chicago community area and containing its identification number, name, geographic boundaries, geographic area, crime count, crime density, average energy intensity, population below poverty, population evaluated for poverty status, and poverty rate. This structure supports geographic visualization, correlation analysis, and regression analysis. However, potential limitations include differences in the time periods represented by each dataset, incomplete building energy reporting, and spatial inaccuracies introduced by assigning entire census tracts to individual community areas using representative points.

#### Data Sources and Usage Terms

The original code and documentation developed for this project are licensed under the [MIT License](https://github.com/avantisingh/DataEthics_FinalProject/blob/main/LICENSE). This license applies only to the project's original materials and does not extend to third-party datasets.

The Chicago Energy Benchmarking, Crimes – 2001 to Present, Chicago community area boundaries, and American Community Survey datasets remain subject to their respective source terms and usage policies. Please refer to the original data sources listed in the References section for additional information.

### Data Quality

#### Energy

The Chicago Energy Benchmarking dataset has several data quality challenges related to completeness, accuracy, timeliness, and consistency. The original dataset contained property-level energy information across multiple reporting years. To establish a consistent timeframe for analysis, records were first filtered to include years 2019 through 2023, resulting in 17,621 records.

Completeness was a significant concern, especially for the primary variable, Site Energy Use Intensity (Site EUI). The initial missing-value assessment found that 26.94% of records lacked Site EUI values. Missingness was strongly associated with reporting status: approximately 98% of records marked “Submitted” and 97% marked “Submitted Data” contained Site EUI values, while nearly all records marked “Not Submitted” or “Exempt” lacked this information. To address this issue, the analysis kept only records with “Submitted” or "Submitted Data” statuses and removed records with missing Site EUI. This reduced the dataset from 17,621 records to 12,870 records.

Accuracy was assessed by examining the format and distribution of Site EUI values. The variable was initially stored as text and therefore needed to be converted to a numeric format. This conversion resulted in 22 additional missing values, which were excluded from subsequent analysis. The remaining values ranged from 0.1 to 965.7 kBtu per square foot, indicating substantial variation in reported building energy intensity. However, because the dataset relies on submitted benchmarking information, individual property measurements could not be independently verified.

Timeliness was addressed by limiting the analysis to reporting years 2019 through 2023 to match up with ACS values as well. This provided a consistent five-year period for examining energy-use patterns.

Consistency was another challenge, particularly with community-area names. The original dataset contained variations in capitalization and formatting which could cause the same community area to appear as separate categories during aggregation. These naming inconsistencies were standardized during the integration process to support accurate grouping and comparison across community areas.

#### Community

Accuracy: The B17001 values reported by ACS are survey based estimates, not exact counts of every person that lives in each tract. Each estimated value also has a margin of error (MOE) that provides the reader an understanding of the degree of sampling error or uncertainty inherent in that value. Therefore, when making tract-level comparisons, it is recommended to be cautious and to keep in mind the MOE value, as it may not be insignificant to the estimated value itself. The estimates are useful to understand general population trends; however, these estimates should not be considered as exact numbers or counts of individual people in the tract. 

Completeness: The unprocessed CSV file contains geographic identifiers, labels, estimates, and margins of error. The cleaning process created two files: one containing tract-level data (poverty_tracts_clean.csv) and a summary of the missing-values, called poverty_missing_values.csv, that describes any fields that were flagged during the cleaning stage. The summary shows four missing values in the poverty_rate_pct field, which were associated with four census tracts that had a poverty-status universe of zero - making the rate undefined (the estimates in themselves were not missing). The notebook did not delete those tract rows but instead made only the calculated poverty rate for them missing.

Timeliness: This dataset includes the ACS 5-year estimate for years 2019–2023, based on data from all five years. They are period based and describe average characteristics across 2019–2023, rather than yearly changes in those characteristics. The five-year estimate allows for tract-level analysis; however, these five-year estimates reflect the state of conditions through 2023 and might not reflect current conditions. This also means that the ACS estimates cannot be directly tied to each year in annual energy data as if they were the annualized version of the poverty measurement.

Consistency: The B17001 category uses predefined poverty categories, while the census geography identifiers enable tract records to be geographically associated with other project data. The notebook retains the GEOID as text, preserving any leading zeros and identifying zero duplicate tract GEOIDs. When carrying out analyses of neighborhood areas, tract points that represent the neighborhood were linked to neighborhood areas for the purpose of aggregating the poverty counts. The linking of tract points was one more data transformation step and could have an effect on how counts are attributed in areas close to a geographic border. The totals associated with community areas incorporate the outcome of the linkage.

#### Crime

The data quality of the crime dataset will be analyzed on the basis of accuracy, completeness, timeliness, and consistency. Accuracy can be divided into syntactic and semantic accuracy. This dataset has syntactic accuracy, as grammar, code syntax, and sentence structure look good. However, semantic accuracy needs to be taken into account when looking at this dataset. The Chicago Police Department collects and maintains the data. However, errors in crime classifications, incident dates, and geographic information may exist, and records may be revised following further investigation. Additionally, Community Area 0 does not exist in Chicago, but within the timeframe of 2019-2023, 1414 total crimes have been associated with that area. In terms of completeness, the crime dataset only has reported crimes, but reported crimes do not necessarily present all criminal activity in a neighborhood. Additionally, the data also has 136 missing Community Areas and 23312 missing longitudes and latitudes. Next, in relation to timeliness, the underlying crime dataset is updated daily. The downloaded CSV represents a snapshot of the data at the time of acquisition and may not reflect subsequent updates. However, this does not largely affect our research as we have chosen a specific timeframe of 2019 to 2023. Lastly, data consistency will be examined. The dataset follows a structured format with standardized variable names and crime classifications. However, changes in classification and reporting practices over time may introduce inconsistencies. Date formats, missing values, duplicate records, and crime categories will be examined during data cleaning.

#### Post-Integration Data Quality Assessment

After integrating the energy benchmarking, crime, and ACS datasets, the resulting dataset was evaluated for accuracy, completeness, timeliness, and consistency.

Accuracy: The integration process combined measurements from three different sources, each with its own geographic structure and reporting methods. Energy records were aggregated by community area, crime incidents were assigned to community areas, and ACS poverty estimates were spatially associated with community areas using census tract boundaries. These transformations allowed the datasets to be compared using a shared geographic unit. However, the accuracy of the final measures depends on the quality of the original records and the geographic assignment process. In particular, spatial aggregation may introduce some uncertainty when census tracts and community area boundaries do not align exactly.

Completeness: The final integrated dataset contains 77 observations, representing all 77 Chicago community areas. However, the presence of a row for every community area does not mean every variable has a valid value. Some ACS poverty estimates could not be calculated for census tracts with a poverty-status universe of zero. These values were retained as missing rather than incorrectly interpreted as zero poverty. Consequently, missing values in the integrated dataset should be considered when interpreting comparisons and statistical results.

Timeliness: The datasets cover overlapping but independently maintained reporting periods. The energy and crime datasets were filtered to support the project's 2019–2023 analysis period, while the socioeconomic measures came from the 2019–2023 American Community Survey five-year estimates. Although these periods overlap, the sources differ in collection methods and update schedules. Therefore, the integrated dataset represents a combination of estimates and reported records from a shared period rather than measurements collected at exactly the same time.

Consistency: Integration improved consistency by organizing all three datasets around Chicago's 77 community areas. The final dataset uses a common geographic unit and clearly defined measures, including average Site Energy Use Intensity, crime count, crime density, poverty population, poverty universe, and poverty rate. However, the original datasets measure different concepts and use different units. For example, energy use is measured in kBtu per square foot, crime density is based on reported incidents per geographic area, and poverty rate is expressed as a percentage. These differences must be considered when comparing variables or interpreting statistical relationships.

Overall, the integration produced a consistent community-area-level dataset suitable for geographic visualization and exploratory statistical analysis. Limitations should be considered when interpreting the project's maps, correlations, and regression results.

### Data Cleaning

#### Energy

The Chicago Energy Benchmarking dataset was cleaned to prepare the building-level energy records for aggregation by community area. First, the dataset was filtered to include reporting years 2019-2023, establishing a consistent timeframe for the analysis. Records were then evaluated based on their reporting status and the availability of Site EUI. Only records with a reporting status of “Submitted” or “Submitted Data” were retained because these categories provided the energy-use information needed for the analysis. Records with missing Site EUI values were also excluded.

Next, the Site EUI variable was converted from its original text format into a numeric format so that energy-use values could be used in calculations. Commas were removed from the value before conversion, and entries that could not be converted to a numeric value were treated as missing. Records without a valid Community Area designation or numeric Site EUI value were removed because they could not be reliably included in the community-level analysis. Finally, the remaining records were grouped by Community Area, and the mean Site EUI was calculated for each area. These average values were then joined with the Chicago community-area geographic boundaries to support mapping and integration with other project datasets.

#### Community

The ACS B17001 table was downloaded to Cook County and stored as a raw CSV file in data/raw/acs_2023/. Cleaning of the data resulted in data/processed/acs_2023/poverty_tracts_clean.csv. According to the project status report, the work captured poverty estimates along with their associated margins of error, confirmed there were no duplicate tract identifiers as well as invalid tract counts and rates, and computed poverty rates at the tract level. Geoid values were retained to facilitate linking of the cleaned observations to tract boundaries.

There are four tracts with a poverty-status universe that is equal to zero, and since it is not possible to calculate a poverty rate using a zero denominator, those were recorded as missing values, rather than being replaced with a value of zero. In the integration notebook, the cleaned ACS observations are linked using GEOID with the census tract boundaries for 2024. Each tract centroid is spatially joined with the Chicago community-area polygons. Then, all the below-poverty estimates and the poverty universe counts are aggregated at the community area-level. After the aggregation, the total area-level poverty rate is calculated.


#### Crime

In order to improve our data quality, the crime dataset has been cleaned for this project. The first step involved converting the Date column into a datetime format and extracting the Year variable for temporal analysis. This helped maintain consistency in formatting. Then, the dataset was filtered to include only years 2019 to 2023. This ensured the dataset met the timeframe requirements and the timeliness requirements of data quality. Then, relevant variables were selected, including Date, Primary Type, Community Area, Year, and Arrest, and missing values, duplicate records, and the distribution of reported crimes across years and crime categories were examined. This helped evaluate the completeness of the dataset. For instance, in Community Area, the geographic identifier was missing for 136 rows, and these rows of data were later dropped while integrating datasets. For the dataset assessment stage, the distribution of reported crimes across Chicago's Community Areas was explored, and the data was aggregated to calculate total reported crimes by Community Area. An additional aggregation of crime counts by Community Area and Year was created to support potential comparisons across neighborhoods and time. Community Area 0, representing unassigned geographic information, was excluded from neighborhood-level analysis in order to improve semantic accuracy.

### Findings
Starting with the crime density map, it can be observed that the highest concentration of reported crimes occurs within a single community area near downtown Chicago, reaching approximately 8,900 crimes per square kilometer. Other areas with relatively high crime densities are located in central and western Chicago, while the northwestern and southernmost community areas generally exhibit lower crime densities. In comparison, the energy intensity map shows a different geographic distribution, with the highest average Site Energy Use Intensity (EUI) occurring in the southeastern region of Chicago. Interestingly, some of the community areas with the highest energy intensity also have relatively low crime densities, suggesting that higher energy intensity does not necessarily correspond to higher crime density. Additionally, the poverty rate map shows that higher poverty rates are predominantly concentrated in the southern and western regions of Chicago. However, the community area with the highest poverty rate does not have the highest crime density and instead has a moderate level of energy intensity. Although some geographic similarities can be observed between the poverty and crime density maps, particularly in western Chicago, these patterns are not consistent throughout the city. When comparing all three maps, there is no clear geographic pattern that consistently connects higher poverty rates, crime density, and energy intensity.

Based on the correlation table, the correlation coefficient between average EUI and poverty rate is 0.06, indicating almost no linear correlation between the average energy intensity of reporting buildings and the percentage of individuals living below the poverty line within each community area. This is further supported by the regression plot between poverty rate and average EUI, where the regression line is nearly horizontal and the data points are widely distributed. Similarly, the correlation coefficient between crime density and average EUI is -0.09, indicating a very weak negative correlation. Although the regression line has a slight downward slope, the correlation coefficient is close to zero, suggesting that average energy intensity has little linear association with crime density.
Finally, the correlation coefficient between crime density and poverty rate is 0.28, which represents a weak positive correlation and is the strongest relationship observed among the three variables. This suggests that community areas with higher poverty rates tend to have higher crime densities. However, this relationship is not consistent across all community areas. This can also be observed in the regression plot between poverty rate and crime density, where the regression line has a positive slope, but several community areas with relatively low poverty rates have some of the highest crime densities. Similarly, some community areas with poverty rates exceeding 50% have relatively low crime densities. These differences indicate that poverty alone cannot explain the distribution of crime across Chicago and that other socioeconomic and geographic factors may need to be considered.

### Visualizations

The following maps illustrate the geographic distribution of energy consumption, reported crime density, and poverty across Chicago's 77 community areas.

**Figure 1. Crime Density Across Chicago Community Areas**

![Crime density across Chicago's 77 community areas](results/maps/crime_density.png)

*This map displays reported crime density across Chicago community areas, allowing comparisons of crime incidents relative to geographic area.*

**Figure 2. Energy Consumption Across Chicago Community Areas**

![Average energy use intensity across Chicago community areas](results/maps/energy_use.png)

*This map displays average Site Energy Use Intensity (Site EUI) across Chicago community areas.*

**Figure 3. Poverty Rates Across Chicago Community Areas**

![Poverty rates across Chicago community areas](results/maps/poverty_rate.png)

*This map displays poverty rates across Chicago community areas using American Community Survey estimates.*

**Figure 4. Correlation Map between Crime Density, Poverty Rates and Average Energy Use 

![Correlation map between crime density, poverty rates and average energy use](results/figures/correlation_heatmap.png)

*This map displays the correlation coefficients between all three cases 

### Future Work
Based on the results obtained from this project, no strong correlation was observed between poverty rates, crime density, and energy intensity across the different community areas in Chicago. As surprising as these results were, a question for future research would be whether similar relationships exist in other cities or if the results differ depending on the geographic location. Expanding this analysis to other major cities within the United States, such as New York, Los Angeles, and Houston, could help determine whether the results obtained are specific to Chicago or whether similar patterns exist across the country. This analysis could also be expanded internationally to determine how differences in economic conditions, infrastructure, government policies, and geographic locations affect the relationships between these three variables. Additionally, it would be interesting to specifically analyze cities with some of the highest crime rates, poverty rates, and energy consumption levels to determine whether stronger correlations exist in areas where these variables are more prominent.
Another area of future work would be to conduct the analysis using smaller geographic units. For this project, Chicago's 77 community areas were selected as the common geographic unit due to differences in how the original datasets were organized. However, each community area covers a relatively large geographic region, and averaging or aggregating the data across these areas may have resulted in the loss of important information. For example, a community area may contain regions with both high and low poverty rates, which would not necessarily be reflected in the overall poverty rate calculated for that community. Conducting a similar analysis using census tracts, census blocks, or smaller geographic regions could provide a more detailed understanding of the distribution of crime, poverty, and energy consumption. This could also help determine whether the lack of strong correlation observed in this project was partially influenced by the geographic unit selected for the analysis. However, using smaller geographic units would require more detailed datasets and additional spatial integration.
The energy analysis could also be expanded, as this project primarily focused on the average Site Energy Use Intensity (Site EUI) of reporting buildings within each community area. Future work could involve separating buildings based on their primary use, such as residential, commercial, educational, and industrial buildings. Different building types have different energy requirements, which could influence the average energy intensity calculated for each community area. Additionally, analyzing electricity and natural gas consumption separately could provide a better understanding of how energy is being utilized. Other factors, such as building age, building size, energy efficiency, occupancy, and local weather conditions, could also be incorporated into the analysis. Rather than only analyzing average energy intensity, future research could compare total energy consumption, energy consumption per capita, and household energy costs. Examining household energy costs in relation to household income could also help determine whether communities with higher poverty rates experience a greater financial burden associated with energy consumption.
Furthermore, additional socioeconomic variables could be incorporated to better understand the factors that influence crime density and energy consumption. Although poverty was the primary socioeconomic variable analyzed in this project, other variables such as unemployment rates, median household income, education levels, housing affordability, population density, and access to public transportation could have stronger relationships with crime and energy consumption. Incorporating these variables would allow for a more comprehensive analysis and could help identify relationships that were not captured by comparing the three original variables alone. Future work could also involve using multiple linear regression to determine how several socioeconomic variables collectively relate to crime density or energy intensity, rather than only examining correlations between individual variables. Comparing crime rates based on population rather than geographic area could also provide an additional perspective on the relationship between crime and socioeconomic conditions.
Finally, future work could focus on analyzing changes in these variables over time. Obtaining data from consistent time periods and conducting the analysis on a yearly basis could help determine whether changes in poverty rates are associated with changes in crime density or energy consumption over time. This could also help identify whether major economic, environmental, or social changes influence these relationships. Overall, expanding the geographic scope, using smaller geographic units, incorporating additional energy and socioeconomic variables, and analyzing temporal trends could provide a more detailed understanding of the relationships between poverty, crime, and energy consumption. These extensions could help determine whether the results obtained from this project are specific to Chicago, influenced by the methods used for data integration and aggregation, or representative of broader patterns across different cities.

### Challenges

#### Energy

Working with the Chicago Energy Benchmarking dataset presented several challenges related to missing data, reporting consistency, and data preparation. One of the primary challenges was handling incomplete Site EUI values. Missingness was strongly associated with reporting status, as records labeled “Not Submitted” or “Exempt” generally lacked energy-use information. We therefore had to evaluate reporting statuses and remove records without usable Site EUI values to ensure that the remaining data could support meaningful analysis.

Another challenge involved converting Site EUI from its original text format into a numeric format. Although most values were converted successfully, some entries could not be interpreted as numeric values and had to be excluded. There were also inconsistencies in community-area information, which required attention when preparing the energy data for integration with the other datasets. These challenges showcased the importance of assessing data completeness and consistency before aggregating energy consumption at the community-area level.

#### Community
A challenge was aligning the census tract geographic units used in the American Community Survey (ACS) with the Chicago community area units used in the project’s other datasets. In order to align the datasets, I obtained broader ACS data and filtered to Cook County tracts, and four of the resulting tracts had a zero population in the poverty categories; hence, they were undefined for poverty rates. I left their rates undefined rather than replacing them with zero, which might imply we have measures. Then, I had to assign representative tract points to each community area so that I could aggregate poverty data; spatial alignment was a delicate process. It required research to find the appropriate time frame for ACS. I initially considered the newer five-year release of 2020–2024, but the file had many missing values and the variable information I needed was minimal. After careful consideration, I felt the best time frame to analyze was 2019–2023. I had to find the right table, and while downloading Census data, I found dozens of tables with similar names and variables. I examined the title, description, label, and geographic level and compared each table in case there were overlapping variables. Finally, I had to explain that the five-year data was a cumulative summary for that time period, and it would not be possible to compare the aggregated data to annual energy consumption, even though the time period was consistent with the time period of the project.

#### Crime
One of the challenges faced with the crime dataset was the size of the data. It was extremely large. Some functions, such as loading the dataframe, were taking too long to run. In order to shorten the dataset, a specific timeframe of 2019 to 2023 was used. Crime density was calculated rather than using raw crime counts to account for differences in the geographic sizes of community areas. This helped make more meaningful comparisons across Chicago neighborhoods and better integrate the crime data with our other datasets. Another challenge encountered during cleaning the crime dataset was the presence of missing Community Area values and records with unassigned geographic information. Since this project requires comparing crime data with neighborhood-level energy performance and socioeconomic datasets, geographic consistency is important. 136 rows of Community Area were missing which we have dropped. Lastly, Community Area 0 was associated with 1,414 reported crimes, despite Chicago having no officially designated Community Area 0. These records represent crimes with unknown or unassigned geographic locations. Since the research focuses on comparing crime rates across Chicago neighborhoods, these records cannot be reliably associated with a specific community area. Therefore, all rows with Community Area 0 were excluded from our neighborhood-level analysis to ensure geographic consistency and meaningful comparisons across community areas.

#### Integration 
The major challenge faced during data integration was that the different datasets were organized using different methods and geographic units. Determining a common unit of linkage was one of the biggest challenges since additional cleaning and standardization needed to be done before the datasets could be combined. Each dataset also required a different method of aggregation, as crime density, average energy intensity, and poverty rates were calculated differently. Additionally, missing community area identifiers and inconsistent naming conventions needed to be addressed to ensure accurate integration. In order to visualize and analyze the correlations between the different datasets on a geographic level, additional Python libraries and GeoJSON files needed to be downloaded. Learning how to work with geographic boundaries, coordinate reference systems, and spatial joins increased the complexity of this step, especially when connecting census tract-level poverty data to Chicago's community areas. Another challenge was ensuring that the integration did not introduce duplicate records or incorrect geographic assignments. 

### How to Reproduce

This project uses a Python-based workflow to automate data validation, cleaning, processing, and geospatial analysis. The workflow is organized into individual scripts that execute the project's Jupyter notebooks in sequence, allowing the full analysis to be reproduced with a single command. To do this, the main project directory is `chicago_project`.

1. Download the Repository

### Download the Repository

Download the Source code (.tar.gz) archive from the project's [tagged GitHub release](https://github.com/avantisingh/DataEthics_FinalProject/releases/tag/final-project) or clone the [main project repository](https://github.com/avantisingh/DataEthics_FinalProject/tree/main). Open a terminal in the extracted or cloned project directory, which contains the `README.md`, `requirements.txt`, `data`, `notebooks`, `reproducibility`, and `results` folders.

2. Set up Python Environment

Python is required to run the workflow. The project's dependencies are provided in `requirements.txt`. Run using: 

`pip install -r requirements.txt`

The workflow uses Python libraries including pandas, NumPy, GeoPandas, Matplotlib, Seaborn, and Jupyter nbconvert.

3. Obtain the Required Datasets

Before running the workflow, ensure that the required input datasets are available in their corresponding directories:
* Chicago Energy Benchmarking: The raw `chicago_energy_raw.csv` file is included in `data/raw/` in the project repository.
* ACS 2023: The raw `ACSDT5Y2023.B17001-Data.csv` file is included in `data/raw/acs_2023/`.
* Community Area Boundaries: Download the [Chicago Community Areas GeoJSON](https://services.arcgis.com/F7DSX1DSNSiWmOqh/ArcGIS/rest/services/Chicago_Community_Areas/FeatureServer/71/query?where=1%3D1&outFields=*&returnGeometry=true&f=geojson) and save it as `community_area.geojson` in `data/boundaries/`.
* Chicago Crime Data: Download the raw [`crime.csv`](https://uofi.app.box.com/s/rtl85w6ni3hawo65pkbn0sh2t8czjk24) file from Box and place it in `data/raw/`. The cleaned [`crime_cleaned.csv`](https://uofi.box.com/s/6no6qfxb6atb41jddh5iga23jkmii35s) file is also available on Box, but it is generated automatically when the workflow runs successfully and is not required as an input.

**Data Integrity Verification:** The project uses SHA-256 checksums to verify the integrity of the required raw input datasets. The expected checksums are stored in `data/checksums.sha256`. During workflow execution, `reproducibility/scripts/verify_checksums.py` calculates the checksums of the local input files and compares them against the saved values. All required datasets must be downloaded and placed in their documented directories before verification can run. The checksum manifest contains file hashes only, not the datasets themselves.

4. Run the Full Workflow

Once the required datasets are in place and the dependencies are installed, execute the following command from the main project directory:

`python reproducibility/run_all.py`

The main workflow script executes in the following order:
1. Check Raw Data: Runs `acquire_data.py` to verify all required input files are present. If a required file is missing, the workflow stops and identifies the missing file.
2. Verify Data Integrity: Runs `verify_checksums.py` to compare the SHA-256 checksums of the raw input datasets against the saved values in `data/checksums.sha256`. If a file does not match its expected checksum, the workflow stops.
3. Process Energy Data: Executes `energy_exploration.ipynb` to clean and aggregate building energy benchmarking records by community area.
4. Process ACS Data: Executes `acs_cleaning.ipynb` to clean the 2023 ACS poverty estimates and generate tract-level poverty data.
5. Process Crime Data: Executes `crime_cleaning.ipynb` to clean the crime records, filter the selected analysis period (2019–2023), and generate the cleaned crime dataset.
6. Run Geospatial Analysis: Executes `Geodata.ipynb` to integrate the processed datasets, conduct spatial analysis, generate maps and figures, and export the final combined dataset and regression results.

Each notebook is executed through its corresponding Python script in `reproducibility/scripts/`. The executed notebooks are saved separately from the original notebooks so that the original analysis files remain unchanged.

5. Workflow Outputs

After successful execution, the workflow generates the following outputs:
* Processed Data (`data/processed/`): Cleaned energy, ACS, and crime datasets, along with the integrated community-area dataset.
* Maps (`results/maps/`): Crime density, energy use intensity, and poverty rate maps.
* Figures (`results/figures/`): Correlation heatmap and scatterplots examining relationships among the three primary variables.
* Tables (`results/tables/`): Regression summary containing the results of the pairwise linear regression analyses.
* Executed Notebooks (`notebooks/`): Executed copies of the original notebooks documenting the completed workflow.

A successful run concludes with the message `Workflow completed`.

6. The workflow processes the datasets using the same cleaning, aggregation, and geospatial integration procedures described throughout this project. The Chicago energy benchmarking dataset is included in the GitHub repository. The Chicago crime dataset is hosted separately through Box because of its large file size. The SHA-256 checksum manifest corresponds to the specific raw dataset versions used in this project. Since the original datasets are regularly updated, users must obtain the same version used to generate the checksum manifest for verification to pass.

All generated processed datasets, maps, figures, and tables can be recreated by obtaining the required input data, installing the dependencies, and running the main workflow script.

#### Data Acquisition and Processing

The following sections document how the individual datasets were originally obtained, explored, cleaned, and prepared for analysis. They describe the development of the project's individual processing notebooks and the decisions made during data preparation. The complete workflow automates these procedures through `python reproducibility/run_all.py`, so users do not need to execute each notebook manually.

##### Energy 

1. The Chicago Energy Benchmarking dataset was obtained from the [City of Chicago Data Portal](https://data.cityofchicago.org/Environment-Sustainable-Development/Chicago-Energy-Benchmarking/xq83-jr8c) and downloaded in CSV format. The original dataset is included in the GitHub repository as `chicago_energy_raw.csv` under `data/raw/`.
2. The raw dataset was imported using Pandas and explored to examine its structure, variables, missing values, and energy-use measurements.
3. Records were filtered to retain the 2019–2023 reporting period to maintain consistency with the other datasets used in the project.
4. Relevant building energy benchmarking variables, including community area information and Site Energy Use Intensity (EUI), were retained for analysis.
5. Community area names were standardized to ensure consistent geographic identification and matching with the other datasets.
6. Site EUI values were converted to numeric format, and records with missing or unusable values needed for the analysis were excluded.
7. The remaining building records were grouped by community area to calculate average Site EUI.
8. The cleaned and aggregated dataset was exported as `chicago_energy.csv` in `data/processed/`. This dataset was subsequently used for geographic integration and analysis.

##### Community 
1. The 2023 ACS 5-Year B17001 table was obtained from [data.census.gov](https://data.census.gov/table/ACSDT5Y2023.B17001).
2. The 2023 ACS 5-Year Estimates Detailed Tables were selected for Cook County, Illinois, including the census tract-level records used in the project.
3. The dataset was downloaded as a ZIP file containing the data CSV, column metadata, and table notes.
4. The extracted `ACSDT5Y2023.B17001-Data.csv` file was placed in `data/raw/acs_2023/`. The original ZIP file, containing the raw data and metadata, is also included in the GitHub repository under the name `ACS data file`.
5. The `acs_cleaning.ipynb` notebook was developed to clean the ACS poverty estimates and generate `poverty_tracts_clean.csv` and `poverty_missing_values.csv` in `data/processed/acs_2023/`.
6. For geographic integration, the project retrieves 2024 Illinois census tract boundaries, filters for Cook County (`COUNTYFP == "031"`), joins the ACS data using GEOID, and assigns census tracts to Chicago community areas using representative points.

##### Crime 

1. The City of Chicago's *Crimes by Date* dataset was obtained from the [City of Chicago Data Portal](https://data.cityofchicago.org/Public-Safety/Crimes-by-date/ata4-bx2a/about_data).
2. The dataset was exported using the website's export function and downloaded in CSV format. The original dataset contains crime records from 2001 to the present.
3. For this project, the analysis was restricted to records from 2019 through 2023 to maintain a consistent reporting period across datasets.
4. The `crime_cleaning.ipynb` notebook was developed to process the crime records. Dates were converted to datetime format, and year information was extracted for filtering and aggregation.
5. Relevant crime and geographic variables were retained, and missing values and crime distributions were examined during the cleaning process.
6. Records assigned to Community Area 0 were excluded because these records did not have a known geographic location. This removed 1,414 records from the analysis.
7. Crime counts were aggregated by Community Area and year for subsequent analysis.
8. The cleaned crime dataset was exported as `crime_cleaned.csv` and uploaded to [Box](https://uofi.box.com/s/6no6qfxb6atb41jddh5iga23jkmii35s) because of its file size.

##### Integration and Analysis

1. Community Area Boundaries: Download the Chicago community-area boundaries from the [Chicago Community Areas ArcGIS Feature Service](https://services.arcgis.com/F7DSX1DSNSiWmOqh/ArcGIS/rest/services/Chicago_Community_Areas/FeatureServer/71/query?where=1%3D1&outFields=*&returnGeometry=true&f=geojson). Save the file as `community_area.geojson` in `data/boundaries/`. The data was loaded using GeoPandas, column names were converted to lowercase, and community area names were standardized by converting them to uppercase and removing unnecessary spaces. These boundaries served as the geographic foundation for integrating the three datasets.

2. Crime Data Integration and Density Mapping:
   - The cleaned crime dataset, `crime_cleaned.csv`, was imported using Pandas.
   - Community area identifiers were converted to numeric values, and records outside the valid range of 1–77 were excluded.
   - Crime records were grouped by community area to calculate total crime counts.
   - The aggregated crime data was merged with the community area boundaries using community area identification numbers.
   - The geographic data was converted to the projected coordinate reference system EPSG:26916 to calculate community area sizes in square kilometers.
   - Crime density was calculated by dividing total reported crimes by geographic area.
   - A choropleth map displaying crime density across Chicago community areas was generated using GeoPandas and Matplotlib.

3. Energy Data Integration and Mapping:
   - The cleaned energy dataset, `chicago_energy.csv`, was imported using Pandas.
   - Community area names were standardized to ensure consistent matching with the geographic boundary dataset.
   - Site Energy Use Intensity (EUI) values were converted to numeric format, and records with missing community area names or EUI values were excluded.
   - The remaining records were grouped by community area to calculate average Site EUI.
   - The aggregated energy dataset was merged with community area boundaries using standardized community area names.
   - A choropleth map displaying average Site EUI across Chicago community areas was generated.

4. ACS Poverty Data Integration and Mapping:
   - The cleaned ACS poverty dataset, `poverty_tracts_clean.csv`, was imported using Pandas.
   - Census tract boundaries were obtained from the 2024 TIGER/Line dataset: [2024 Illinois Census Tracts](https://www2.census.gov/geo/tiger/TIGER2024/TRACT/tl_2024_17_tract.zip).
   - Census tract boundaries were filtered for Cook County using `COUNTYFP == "031"` and merged with ACS poverty data using the `GEOID` identifier.
   - Both geographic datasets were converted to EPSG:3435.
   - Representative points were generated for each census tract, and a spatial join was performed to assign census tracts to Chicago community areas.
   - Population counts were aggregated by community area. Poverty rates were calculated by dividing the population below poverty by the population evaluated for poverty status and multiplying by 100.
   - A choropleth map displaying poverty rates across Chicago community areas was generated.

5. Dataset Integration:
   - The three aggregated datasets—energy use, crime density, and poverty rates—were combined using exact left joins based on standardized community area names.
   - One-to-one validation was applied during the joins to prevent duplicate records.
   - The resulting integrated dataset contained 77 Chicago community areas and 10 attributes.
   - Missing values and the dimensions of the final dataset were examined following integration.
   - The integrated dataset was exported as `combined_community_area.csv` in `data/processed/`.

6. Correlation and Regression Analysis:
   - A correlation matrix was calculated using Pandas and visualized using Seaborn to examine relationships among average Site EUI, crime density, and poverty rate.
   - Scatter plots with linear regression lines were generated for each pair of variables.
   - An additional scatter plot displayed poverty rate, crime density, and average EUI simultaneously.
   - SciPy was used to calculate Pearson correlation coefficients, p-values, regression slopes, R-squared values, and 95% confidence intervals to evaluate relationships between the variables.
   - Regression results were exported as `regression_summary.csv` in `results/tables/`.
   - The resulting maps and figures were saved in `results/maps/` and `results/figures/`, respectively.

### References

City of Chicago. (n.d.). *Chicago Community Areas* [ArcGIS Feature Service]. https://services.arcgis.com/F7DSX1DSNSiWmOqh/ArcGIS/rest/services/Chicago_Community_Areas/FeatureServer/71

City of Chicago. (n.d.). *Chicago Energy Benchmarking*. Chicago Data Portal. https://data.cityofchicago.org/Environment-Sustainable-Development/Chicago-Energy-Benchmarking/xq83-jr8c

City of Chicago. (n.d.). *Crimes by date*. Chicago Data Portal. https://data.cityofchicago.org/Public-Safety/Crimes-by-date/ata4-bx2a/about_data

U.S. Census Bureau. (2024). *2023 American Community Survey 5-year estimates, Detailed Table B17001: Poverty status in the past 12 months by sex by age*. https://data.census.gov/table/ACSDT5Y2023.B17001

U.S. Census Bureau. (2024). *American Community Survey multiyear accuracy of the data (2019–2023)*. https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/MultiyearACSAccuracyofData2023.pdf

### Supporting Metadata and Documentation

- `README.md`: Project overview, data sources, directory structure, and reproduction instructions.
- `requirements.txt`: Python dependencies and package versions required to run the project.
- `dcat_final.json`: Dataset metadata describing the project's data resources.
- `reproducibility/`: Scripts for acquiring data and executing the analysis workflow.
- `Chicago_Combined_Data_Dictionary.xlsx`: Data dictionary documenting the variables in the final integrated dataset, including their descriptions, data types, units, and sources.
