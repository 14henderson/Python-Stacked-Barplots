<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Likert-example-graph.png?raw=true" width=100% alt="Example Horizontal Stacked Barchart created using this library, showing Likert-scale data.">
</p>

## About

Python-Stacked-Barplots is a Python library that makes it easy to create, customise, save, and diplay **horizontal stacked barcharts**. This library currently supports left-aligned and centred horizontal barplots, but there are future plans to expand this. This library has been written with the intention of being both easy to use, and support a lot of flexibility. 

## Simple Use

Python-Stacked-Barplots follows a simple pipeline for use. See code snippet below for simple example use.

1. Create a StackedBarplot object using one of the base plotting methods (i.e., basic, centred, normalised, normalised_centred),
2. Apply style changes to the plot where appropriate,
3. Call render() on your StackedBarplot object to render the plot, and either save() or show() to save or display it (or both).

#### Basic Plot

```Python
import stackedbarplots

results = {"Category 1": [10, 5, 3, 11], "Category 2": [4, 2, 9, 12], "Category 3": [11, 12, 3, 4]}
series_labels = ["Series 1", "Series 2", "Series 3", "Series 4"]
basic_plot = stackedbarplots.basic(results, series_labels)

basic_plot.render()
basic_plot.save("Example-Graph-1.png")
```

<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/Fix(README)-Updated-Readme/readmefigures/Example-Graph-1.png?raw=true" width=60% alt="Example 1 Horizontal Stacked Barchart created using this library.">
</p>

#### Centred Plot

A centred horizontal stacked bar chart can easily be drawn from the same data by calling centred(). See code snippet below for simple example use.

```Python
import stackedbarplots

results_2 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_2 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]
centre_plot = stackedbarplots.centred(results_2, series_labels_2)

centre_plot.render()
centre_plot.save("Example-Graph-2.png")
```

<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/Fix(README)-Updated-Readme/readmefigures/Example-Graph-2.png?raw=true" width=60% alt="Example 2 Horizontal Stacked Barchart created using this library.">
</p>

#### Simple Custom-Styled Plot

Custom style settings from the StackedBarplot object can easily be changed. See following code snippet below for simple example use.

```Python
import stackedbarplots

custom_results = {"1980": [26.42, 33, 47.39], "1990": [39.61, 28.53, 43.60], "2000": [47.90, 29.87, 43.98], "2010": [51.14, 28.10, 38.8], "2020": [57.29, 29.88, 37.07]}
custom_series_labels = ["Poultry", "Pork", "Beef"]
custom_colours = stackedbarplots.ColourGradient()
custom_colours.set_colour_gradient_list([
    (92, 128, 186),
    (241, 137, 87),
    (213, 81, 83)
])
custom_plot = stackedbarplots.basic(custom_results, custom_series_labels, bar_colours=custom_colours, title="Per capita meat consumption in the United States", subtitle="Average per capita meat availability, measured in kilograms per year. This data does not account for consumption-level waste, and therefore actual per capita intake will be slightly lower than meat availability. See https://ourworldindata.org/grapher/per-capita-meat-usa.")
custom_plot.set_legend_style(show=True)
custom_plot.set_bar_val_label_style(format="{0:.2f} kg")
custom_plot.set_axis_style(x_axis_format="{0:.0f} kg")
custom_plot.set_axis_title_style(y_label="Survey year", x_label="Meat type")
custom_plot.render()
custom_plot.show()
```

<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/Fix(README)-Updated-Readme/readmefigures/Example-Graph-3.png?raw=true" width=60% alt="Example 3 Horizontal Stacked Barchart created using this library.">
</p>

#### Advanced Custom-Style Plot

```Python
import stackedbarplots
pov_results = {"Sub-Saharan Africa": [43.3, 48.4, 7.5, 0.8],
                    "MENA, Afghanistan and Pakistan": [14.5, 52.6, 24.1, 8.8],
                    "World": [9.8, 41.7, 28.6, 19.9],
                    "Latin America and Caribbean": [4, 26.7, 48.2, 21.1],
                    "South Asia": [1.7, 81.9, 16, 0.4],
                    "East Asia and Pacific": [1.6, 30.1, 47.9, 20.4],
                    "North America": [0.9, 1, 10.1, 88],
                    "Europe and Central Asia": [0.5, 5.7, 30.6, 63.2]}
pov_series = ["Below $3 a day", "\\$3-\\$10 a day", "\\$10-\\$30 a day", "Above \\$30 a day"]
custom_colours = stackedbarplots.ColourGradient()

#Colourblind friendly colour palette from https://jfly.uni-koeln.de/color/image/pallete.jpg
custom_colours.set_colour_gradient_list([
    (220, 159, 0),
    (86, 180, 233),
    (0, 158, 115),
    (204, 121, 167)
])

poverty_plot = stackedbarplots.normalised(pov_results, pov_series, bar_colours=custom_colours)
poverty_plot.set_legend_style(show=True)
poverty_plot.set_fig_style(title="Distribution of population between different poverty lines",
                            subtitle="This data is adjusted for inflation and differences in living costs between countries. See https://ourworldindata.org/grapher/distribution-of-population-between-different-poverty-thresholds-stacked-bar.")
poverty_plot.render()
basic_plot.save("COVID-Deaths-EU-Tests-Fig.png")
```

<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/Fix(README)-Updated-Readme/readmefigures/Pop-Lines-Dist-Fig.png?raw=true" width=90% alt="Example 4 Horizontal Stacked Barchart created using this library.">
</p>

#### Other Plots

As well as the different types of horizontal stacked barcharts highlighted above, this library allows you to make:

> Normalised Plots
> Normalised and Centred Plots

## Technical implementation
* Written in Python 3.14. Tested and runs on version 3.10 minimum.
* Written in pure python and minimal dependencies.
* Open to collaboration: create new and accessible style configurations easily.
* Written with Pylint following (where sensible) the Google-style documentation.


Copyright (c) 2026 Niklas Henderson