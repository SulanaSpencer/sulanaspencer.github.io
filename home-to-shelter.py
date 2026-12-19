#Route Network Analysis:

import arcpy

#This allows the outputs to be overwritten
arcpy.env.overwriteOutput = True

#-----------------------------------------------------------------------------
#1. Set up parameters which will function as the inputes in the ArcGISPro tool
#-----------------------------------------------------------------------------

Home_Input_Layer = arcpy.GetParameterAsText(0) #The point layer with the home location
Shelter_Input_Layer = arcpy.GetParameterAsText(1) #The shelter address point layer for whichever shelter is being used
Fire_Barrier_Input_Layer = arcpy.GetParameterAsText(2)#The fire polygon barrier that will impact the rout

Route_Output_Layer = arcpy.GetParameterAsText(3) #Generates the output road route feature class

#-----------------------------------------------------------------------------
#2. Network Source (Needed to create the network analysis)
#-----------------------------------------------------------------------------
#This is to use the ArcGIS Online routing system rather then having to create out own network dataset
Network_Source = "https://www.arcgis.com/"

#-----------------------------------------------------------------------------
#3. Generate the Route Network Analysis
#-----------------------------------------------------------------------------
#This will find the evacuation route from a home (point layer) to an evacuation shelter
Route_Analysis = arcpy.nax.Route(Network_Source)

#-----------------------------------------------------------------------------
#4. Set the Travel Mode parameters of the Network Analysis
#-----------------------------------------------------------------------------
Travel_Modes = arcpy.nax.GetTravelModes(Network_Source)

#This makes sure that the analysis uses driving time so that the tool wil determine the best route to take, not just the closest in terms of distance
Route_Analysis.travelMode = Travel_Modes["Driving Time"]

#-----------------------------------------------------------------------------
#5. Put the inputs in the Network Analysis
#-----------------------------------------------------------------------------
#The home address and shelter layers will be used as the Stops
Route_Analysis.load(
    arcpy.nax.RouteInputDataType.Stops,
    Home_Input_Layer
)
Route_Analysis.load(
    arcpy.nax.RouteInputDataType.Stops,
    Shelter_Input_Layer
)

#Generate a message that confirms that the Stops were loaded in
arcpy.AddMessage("The Stops have been loaded.")


#-----------------------------------------------------------------------------
#6. Load the fire polygon barrier
#-----------------------------------------------------------------------------
Route_Analysis.load(
    arcpy.nax.RouteInputDataType.PolygonBarriers,
    Fire_Barrier_Input_Layer
)

#Generate a message that confirms that the Barrier was loaded in
arcpy.AddMessage("The Barrier has been loaded.")

#-----------------------------------------------------------------------------
#7. Solve Analysis to solve the Route Network Analysis
#-----------------------------------------------------------------------------
Result = Route_Analysis.solve()


#-----------------------------------------------------------------------------
#8. Export the results of the network analysis 
#-----------------------------------------------------------------------------

if Result.solveSucceeded:
    Result.export(
        arcpy.nax.RouteOutputDataType.Routes,
        Route_Output_Layer
)
    #Generate a message that confirms that the Facilities and Incident were loaded in
    arcpy.AddMessage("The Route Network Analysis has been completed correctly.")
    arcpy.AddMessage("The evacuation routes have been saved to: " + Route_Output_Layer)

else:
    arcpy.AddError("The Route Network Analysis failed. Check the inputs.")









