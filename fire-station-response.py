#Closest Facility Network Analysis:

import arcpy

#This allows the outputs to be overwritten
arcpy.env.overwriteOutput = True

#-----------------------------------------------------------------------------
#1. Set up parameters which will function as the inputes in the ArcGISPro tool
#-----------------------------------------------------------------------------

Fire_Station_Input_Layer = arcpy.GetParameterAsText(0) #The point layer with the fire station locations
Fire_Perimeter_Input_Layer = arcpy.GetParameterAsText(1) #The fire perimeter polygon layer for whichever fire is being used

Fire_Point_Output_Layer = arcpy.GetParameterAsText(2) #Generates the output fire incident point (centorid point) from the fire polygon
Routes_Output_Layer = arcpy.GetParameterAsText(3) #Generates output road route feature class 

#Optional parameter to find the number of fire stations that should be the first to respond
#For our project - the number of fire stations we are looking for is 3
Number_of_Fire_Stations = int(arcpy.GetParameterAsText(4))


#-----------------------------------------------------------------------------
#2. Network Source (Needed to create the network analysis)
#-----------------------------------------------------------------------------
#This is to use the ArcGIS Online routing system rather then having to create out own network dataset
Network_Source = "https://www.arcgis.com/"


#--------------------------------------------------------------------------------------------------
#3. Convert the fire perimeter polygon layer into an a point feature using the polygon's centroid
#--------------------------------------------------------------------------------------------------

#This will generate the centroid point for the fire perimeter polygon
arcpy.management.FeatureToPoint(
    in_features=Fire_Perimeter_Input_Layer,
    out_feature_class=Fire_Point_Output_Layer,
    point_location="INSIDE"
)
#Generate a message that confirms that the polygon has been converted into a centroid point
arcpy.AddMessage("The fire perimeter has been converted to a centroid point.")

#-----------------------------------------------------------------------------
#4. Generate the Closest Facility Network Analysis
#-----------------------------------------------------------------------------

Closest_Facility = arcpy.nax.ClosestFacility(Network_Source)

#-----------------------------------------------------------------------------
#5. Set the Travel Mode parameters of the Network Analysis
#-----------------------------------------------------------------------------

Travel_Modes = arcpy.nax.GetTravelModes(Network_Source)

#This makes sure that the analysis uses driving time so that the tool wil determine the 3 fire stations that would be the fastest responders, not just the closest in terms of distance
Closest_Facility.travelMode = Travel_Modes["Driving Time"]

#Determine the 3 fire stations that should respond (or whichever value the user inputs within the tool - 3 is used for our case)

Closest_Facility.defaultTargetFacilityCount = Number_of_Fire_Stations

#-----------------------------------------------------------------------------
#6. Put the inputs in the Network Analysis
#-----------------------------------------------------------------------------
#The fire stations layer will be used as the Facilities
Closest_Facility.load(
    arcpy.nax.ClosestFacilityInputDataType.Facilities,
    Fire_Station_Input_Layer
)

#The fire centroid point is used as the Incident
Closest_Facility.load(
    arcpy.nax.ClosestFacilityInputDataType.Incidents,
    Fire_Point_Output_Layer
)

#Generate a message that confirms that the Facilities and Incident were loaded in
arcpy.AddMessage("The Facilities and Incident have been loaded.")


#-----------------------------------------------------------------------------
#7. Solve Analysis to solve the Closest Facility Network Analysis
#-----------------------------------------------------------------------------
Result = Closest_Facility.solve()

#-----------------------------------------------------------------------------
#8. Export the results of the network analysis 
#-----------------------------------------------------------------------------

if Result.solveSucceeded:
    Result.export(
        arcpy.nax.ClosestFacilityOutputDataType.Routes,
        Routes_Output_Layer
)
    #Generate a message that confirms that the Facilities and Incident were loaded in
    arcpy.AddMessage("The Closest Facility Network Analysis has been completed correctly.")
    arcpy.AddMessage("The top 3 responding fire station routes have been saved to: " + Routes_Output_Layer)

else:
    arcpy.AddError("The Closest Facility Network Analysis failed. Check the inputs.")

    

    
        





