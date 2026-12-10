# Classes

![Class diagram](assets/class-diagram.png)

For the class diagram we tried to "keep it stupid simple" (KISS) and stick to 5 classes and an interface. 

1) PlaceSnapshot: This is the central class. It holds a dataframe with all Places of one year.
2) PlaceType: The kind of places that we want to show on the map. For example nightclubs and spätis. 
3) Place: created by the nearest() function of PlaceSnapshot. For displaying a list of the top n nearby clubs. 
4) PlaceChange: holds the difference of Places between then and now as geodataframes. duplicated? or by reference? 
5) PlaceRepository: interface that allows switching the data source
6) CsvPlaceRepository: implements PlaceRepository and has methods to retrieve data from the csvs, notably creating the PlaceSnapshots.

Important note: All computation happens on the geodataframes which are vectorized and fast. Creating a place object for each datapoint would be quite slow. The Place object are currently only created for the displaying the list of nearby places. 
