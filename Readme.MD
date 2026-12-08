# Mapping Energy Consumption, Socioeconomic, and Crime Patterns Across Chicago Community Areas
# *An Integrated Analysis of Urban Communities*

## Sharanya Gupta, Jasmitha Kantheti, Avanti Singh, Anjana Yaramaka

### Summary

This project investigates the relationships between energy consumption, crime, and socioeconomic conditions across Chicago’s 77 community areas through the integration of multiple publicly available datasets. Urban communities experience different environmental, economic, and social conditions, and examining these factors together can provide a broader understanding of how neighborhood characteristics vary throughout a city. By combining energy benchmarking records, crime data, and socioeconomic indicators, this project aims to identify geographic patterns and explore potential relationships between energy use, crime, and poverty across Chicago.

Three primary datasets were incorporated into the analysis. The first dataset, Chicago Energy Benchmarking, provides building-level information about energy performance, including Site Energy Use Intensity (Site EUI), measured in kBtu per square foot. These records were aggregated by community area to calculate average energy use intensity. The second dataset contains reported crime incidents in Chicago, which were organized geographically to examine crime patterns across community areas. Crime counts were also standardized by geographic area to calculate crime density. The third dataset uses American Community Survey (ACS) data to examine poverty levels. Because the ACS data is organized by census tract rather than Chicago community area, geographic processing was required to connect census tract information to the corresponding community areas. Together, these datasets provide complementary measures of building energy use, reported crime, and neighborhood socioeconomic conditions.

To integrate the datasets, each source was processed and organized around Chicago’s community areas as the common geographic unit. Energy records were grouped by community area to calculate average Site EUI, crime incidents were aggregated to calculate crime counts and crime density, and census tract poverty estimates were spatially assigned and aggregated to community areas. These measures were then combined into a single geospatial dataset.

The final integrated dataset contains 77 observations, representing Chicago’s 77 community areas, and includes measures of crime count, crime density, average Site EUI, the population below the poverty level, the poverty universe, and poverty rate. This dataset was used to create geographic visualizations and examine pairwise relationships among energy consumption, crime density, and poverty rates through correlation analysis and linear regression.

Overall, the analysis identified a weak positive relationship between poverty rate and crime density, while the relationships between poverty and energy use and between energy use and crime density were not statistically significant. These findings suggest that the three measures do not necessarily vary together across Chicago’s community areas. More broadly, this project demonstrates how integrating multiple publicly available datasets within a shared geographic unit makes it possible to examine neighborhood characteristics that might otherwise be studied independently.

### Data Profile

#### Dataset Overviews

##### Energy

The Chicago Energy Benchmarking dataset was obtained from the City of Chicago Data Portal. {LINK} It is maintained by the City of Chicago Sustainability Program and contains publicly available energy benchmarking information for properties covered by Chicago's Building Energy Use Benchmarking Ordinance.

The dataset provides information about the energy performance of properties throughout Chicago. It includes energy consumption measurements, property characteristics, and greenhouse gas emissions information. For this project, Site Energy Use Intensity (Site EUI) was selected as the primary energy metric. Site EUI measures the amount of energy consumed by a property relative to its floor area and is reported in thousands of British thermal units per square foot (kBtu/sq ft). This measurement allows energy consumption to be compared across properties of different sizes.

The original dataset was downloaded from the City of Chicago Data Portal in CSV format using the portal's export functionality and loaded into Python using the pandas library. The original export contained 28,329 records and 30 variables. A separate CSV file was then filtered to include reporting years 2019-2023 for the project analysis. The filtered dataset used in the latest analysis notebook contains 12,870 records and 30 variables.

The dataset covers properties located throughout Chicago, Illinois. Geographic information includes property addresses, ZIP codes, community area designations, and latitude and longitude coordinates. However, the dataset does not represent every building in Chicago as it focuses on properties covered by the city's energy benchmarking ordinance.

Several variables were particularly relevant to this project. The “Data Year” variable identifies the reporting year, while “Community Area” provides the geographic identifier used to connect energy records to Chicago's 77 community areas. The “Site EUI (kBtu/sq ft)” variable was used to measure building energy performance. Additional property information, including “ID”, “Primary Property Type”, and “Gross Floor Area - Buildings (sq ft)”, provides context about the individual properties represented in the dataset. For the analysis, Site EUI values were converted to numeric format, records with missing community area or Site EUI values were excluded, and the remaining observations were grouped by community area to calculate average Site EUI.

The dataset is publicly accessible through the City of Chicago Data Portal and can be downloaded without a special application or institutional account. It was obtained directly from the portal as a CSV file and stored locally for analysis. Although the dataset is publicly available, the portal lists its licensing information as "See Terms of Use" rather than assigning a specific open-data license. Users accessing, reproducing, or redistributing the data should follow the City of Chicago's published Terms of Use.

##### Community

##### Crime

The third dataset selected for the project is Crimes – 2001 to Present from the City of Chicago Data Portal and maintained by the Chicago Police Department. The dataset contains approximately 8.69 million records and 22 variables as of December 6, 2026. It provides information about reported crime incidents, including incident dates, crime classifications, and geographic information. Relevant variables include ID, Date, Primary Type, Description, Year, and Community Area. These fields allowed us to examine how reported crime patterns vary across neighborhoods and compare those patterns with building energy performance and socioeconomic characteristics. The dataset covers crimes that are updated daily from 2001 to the present and covers the city of Chicago, including its 77 community areas. The original file format is CSV, but it is also available in JSON, XML, XLSX, KML, KMZ, and shapefile. The Crimes by date dataset was obtained from the City of Chicago Data Portal and downloaded directly in CSV format using the portal’s export functionality. An alternative method of accessing the dataset is through the Socrata Open Data API (SODA), which allows users to programmatically retrieve, filter, and select relevant records in JSON or CSV format. The original dataset is publicly available and free to access without registration under the City of Chicago Data Portal’s Terms of Use and is free to access for academic research. Users must respect privacy restrictions, including the prohibition against identifying exact incident addresses, and acknowledge the limitations of the reported crime data. Access and redistribution are subject to the City of Chicago’s Terms of Use. To protect individual privacy, incident addresses are anonymized at the block level, and users are prohibited from attempting to identify exact incident locations. The cleaned crime dataset can be found within the main branch of DataEthics_Final Project under the crime_cleaned box link within GitHub. The analysis will focus on reported crime patterns and will account for differences in neighborhood population when comparing crime rates across community areas.

#### Dataset Integration

### Data Quality

#### Energy

The Chicago Energy Benchmarking dataset has several data quality challenges related to completeness, accuracy, timeliness, and consistency. The original dataset contained property-level energy information across multiple reporting years. To establish a consistent timeframe for analysis, records were first filtered to include years 2019 through 2023, resulting in 17,621 records.

Completeness was a significant concern, especially for the primary variable, Site Energy Use Intensity (Site EUI). The initial missing-value assessment found that 26.94% of records lacked Site EUI values. Missingness was strongly associated with reporting status: approximately 98% of records marked “Submitted” and 97% marked “Submitted Data” contained Site EUI values, while nearly all records marked “Not Submitted” or “Exempt” lacked this information. To address this issue, the analysis kept only records with “Submitted” or "Submitted Data” statuses and removed records with missing Site EUI. This reduced the dataset from 17,621 records to 12,870 records.

Accuracy was assessed by examining the format and distribution of Site EUI values. The variable was initially stored as text and therefore needed to be converted to a numeric format. This conversion resulted in 22 additional missing values, which were excluded from subsequent analysis. The remaining values ranged from 0.1 to 965.7 kBtu per square foot, indicating substantial variation in reported building energy intensity. However, because the dataset relies on submitted benchmarking information, individual property measurements could not be independently verified.

Timeliness was addressed by limiting the analysis to reporting years 2019 through 2023 to match up with ACS values as well. This provided a consistent five-year period for examining energy-use patterns.

Consistency was another challenge, particularly with community-area names. The original dataset contained variations in capitalization and formatting which could cause the same community area to appear as separate categories during aggregation. These naming inconsistencies were standardized during the integration process to support accurate grouping and comparison across community areas.

#### Community

#### Crime

The data quality of the crime dataset will be analyzed on the basis of accuracy, completeness, timeliness, and consistency. Accuracy can be divided into syntactic and semantic accuracy. This dataset has syntactic accuracy, as grammar, code syntax, and sentence structure look good. However, semantic accuracy needs to be taken into account when looking at this dataset. The Chicago Police Department collects and maintains the data. However, errors in crime classifications, incident dates, and geographic information may exist, and records may be revised following further investigation. Additionally, Community Area 0 does not exist in Chicago, but within the timeframe of 2019-2023, 1414 total crimes have been associated with that area. In terms of completeness, the crime dataset only has reported crimes, but reported crimes do not necessarily present all criminal activity in a neighborhood. Additionally, the data also has 136 missing Community Areas and 23312 missing longitudes and latitudes. Next, in relation to timeliness, the underlying crime dataset is updated daily. The downloaded CSV represents a snapshot of the data at the time of acquisition and may not reflect subsequent updates. However, this does not largely affect our research as we have chosen a specific timeframe of 2019 to 2023. Lastly, data consistency will be examined. The dataset follows a structured format with standardized variable names and crime classifications. However, changes in classification and reporting practices over time may introduce inconsistencies. Date formats, missing values, duplicate records, and crime categories will be examined during data cleaning.

### Data Cleaning

The Chicago Energy Benchmarking dataset was cleaned to prepare the building-level energy records for aggregation by community area. First, the dataset was filtered to include reporting years 2019-2023, establishing a consistent timeframe for the analysis. Records were then evaluated based on their reporting status and the availability of Site EUI. Only records with reporting status of “Submitted” or “Submitted Data” were retained because these categories provided the energy-use information needed for the analysis. Records with missing Site EUI values were also excluded.

Next, the Site EUI variabile was converted from its original text format into a numeric format so that energy-use values could be used in calculations. Commas were removed from the value before conversion, and entries that could not be converted to numeric value were treated as missing. Records without a valid Community Area designation or numeric Site EUI value were removed because they could not be reliably included in the community-level analysis. Finally, the remaining records were grouped by Community Area, and the mean Site EUI was calculated for each area. These average values were then joined with the Chicago community-area geographic boundaries to support mapping and integration with other project datasets.

#### Energy

#### Community

#### Crime

In order to improve our data quality, the crime dataset has been cleaned for this project. The first step involved converting the Date column into a datetime format and extracting the Year variable for temporal analysis. This helped maintain consistency in formatting. Then, the dataset was filtered to include only years 2019 to 2023. This ensured the dataset met the timeframe requirements and the timeliness requirements of data quality. Then, relevant variables were selected, including Date, Primary Type, Community Area, Year, and Arrest, and missing values, duplicate records, and the distribution of reported crimes across years and crime categories were examined. This helped evaluate the completeness of the dataset. For instance, in Community Area, the geographic identifier was missing for 136 rows, and these rows of data were later dropped while integrating datasets. For the dataset assessment stage, the distribution of reported crimes across Chicago's Community Areas was explored, and the data was aggregated to calculate total reported crimes by Community Area. An additional aggregation of crime counts by Community Area and Year was created to support potential comparisons across neighborhoods and time. Community Area 0, representing unassigned geographic information, was excluded from neighborhood-level analysis in order to improve semantic accuracy.

### Findings

### Future Work

### Challenges

#### Energy

Working with the Chicago Energy Benchmarking dataset presented several challenges related to missing data, reporting consistency, and data preparation. One of the primary challenges was handling incomplete Site EUI values. Missingness was strongly associated with reporting status, as records labels “Not Submitted” or “Exempt” generally lacked energy-use information. We therefore had to evaluate reporting statuses and remove records with usable Site EUI values to ensure that the remaining data could support meaningful analysis.

Another challenge involved converting Site EUI from its original text format into a numeric format. Although most values were converted successfully, some entries could not be interpreted as numeric values and had to be excluded. There were also inconsistencies in community-area information, which required attention when preparing the energy data for integration with the other datasets. These challenges showcased the importance of assessing data completeness and consistency before aggregating energy consumption at the community-area level.

#### Community

#### Crime
One of the challenges faced with the crime dataset was the size of the data. It was extremely large. Some functions, such as loading the dataframe, were taking too long to run. In order to shorten the dataset, a specific timeframe of 2019 to 2023 was used. Crime density was calculated rather than using raw crime counts to account for differences in the geographic sizes of community areas. This helped make more meaningful comparisons across Chicago neighborhoods and better integrate the crime data with our other datasets. Another challenge encountered during cleaning the crime dataset was the presence of missing Community Area values and records with unassigned geographic information. Since this project requires comparing crime data with neighborhood-level energy performance and socioeconomic datasets, geographic consistency is important. 136 rows of Community Area were missing which we have dropped. Lastly, Community Area 0 was associated with 1,414 reported crimes, despite Chicago having no officially designated Community Area 0. These records represent crimes with unknown or unassigned geographic locations. Since the research focuses on comparing crime rates across Chicago neighborhoods, these records cannot be reliably associated with a specific community area. Therefore, all rows with Community Area 0 were excluded from our neighborhood-level analysis to ensure geographic consistency and meaningful comparisons across community areas.

### How to Reproduce

### References

### Supporting Metadata and Documentation
