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

### Data Cleaning

#### Energy

#### Community

#### Crime

### Findings

### Future Work

### Challenges

### How to Reproduce

### References

### Supporting Metadata and Documentation
