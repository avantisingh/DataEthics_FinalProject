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

##### Community

##### Crime

#### Dataset Integration

### Data Quality

#### Energy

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
