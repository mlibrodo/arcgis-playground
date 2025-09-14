# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
    from arcgis.gis import GIS
    from IPython.display import display

    # dataset
    # Current Wildland Fire Incident Locations
    # https://data-nifc.opendata.arcgis.com/datasets/nifc::current-wildland-fire-incident-locations/about

    gis = GIS()
    print("Logged in as anonymous user to " + gis.properties.portalName)

    # https://data-nifc.opendata.arcgis.com/search?tags=cy_wildlandfire_opendata%2CCategory
    # this is the WFIGS 2025 Interagency Fire Perimeters to Date
    # Best available perimeters for all reported wildland fires in the United States in the current year to date
    # https://www.arcgis.com/home/item.html?id=7c81ab78d8464e5c9771e49b64e834e9
    gis.content.get('7c81ab78d8464e5c9771e49b64e834e9')


    # https://data-nifc.opendata.arcgis.com/datasets/4181a117dc9e43db8598533e29972015_0/explore?location=0.000000%2C0.000000%2C1.62
    # Current Wildland Fire Incident Locations
    # Point locations for recent and ongoing wildland fires in the United States.
    # https://www.arcgis.com/home/item.html?id=4181a117dc9e43db8598533e29972015
    current_incidents = gis.content.get('4181a117dc9e43db8598533e29972015')
    display(current_incidents)

    # Access the feature layer
    layer = current_incidents.layers[0]

    # Case-insensitive query for IncidentName containing "Garnet"
    where = "UPPER(IncidentName) LIKE UPPER('%GARNET%')"
    result = layer.query(
        where=where,
        out_fields="IncidentName,POOState,POOCounty,CreatedOnDateTime,PercentContained",
        return_geometry=False
    )

    print(f"Found {len(result.features)} incidents")
    for f in result.features:
        attrs = f.attributes
        print(
            f"{attrs['IncidentName']} | "
            f"{attrs.get('POOState', '')} | "
            f"{attrs.get('POOCounty', '')} | "
            f"Created: {attrs.get('CreatedOnDateTime')} | "
            f"Contained: {attrs.get('PercentContained')}")

    # map1 = gis.map()
    #
    # map1.extent = current_incidents.extent
    # map1  # display
    # map1.add_layer(current_incidents)

    # map1.export_to_html("wildfire_map.html", title="Current Wildland Fire Incidents")
    # print("Saved wildfire_map.html")

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
