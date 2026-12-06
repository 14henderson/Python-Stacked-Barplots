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

```Python
import stackedbarplots
data = {"Category 1": [10, 5, 3, 11], "Category 2": [4, 2, 9, 12], "Category 3": [11, 12, 3, 4]}
series_labels = ["Series 1", "Series 2", "Series 3", "Series 4"]

basic_plot = stackedbarplots.basic(data, series_labels)
basic_plot.render()
basic_plot.show()
```
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Example-Graph-1.png?raw=true" width=70% alt="Example 1 Horizontal Stacked Barchart created using this library.">
</p>

## Types of Plot
This library supports four types of basic horizontal stacked barplot, basic, centred, normalised, and centred-normalised. These plot types are wrapper methods that create a StackedBarplot object with given style presets (although note that normalised plot styles normalise data), and are included for simple ease-of-use for users. Examples of different plot types provided below.

<details>
<summary>View basic plot</summary>

#### Basic Plot
```Python
import stackedbarplots

results = {"Category 1": [10, 5, 3, 11], "Category 2": [4, 2, 9, 12], "Category 3": [11, 12, 3, 4]}
series_labels = ["Series 1", "Series 2", "Series 3", "Series 4"]

basic_plot = stackedbarplots.basic(results, series_labels)
basic_plot.render()
basic_plot.show()
```
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Basic-Graph.png?raw=true" width=70% alt="Example of Basic Graph Horizontal Stacked Barchart created using this library.">
</p>
</details>


<details>
<summary>View centred plot</summary>

#### Centred Plot
```Python
import stackedbarplots

results_2 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_2 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]

centre_plot = stackedbarplots.centred(results_2, series_labels_2, title="Example centred plot.")
centre_plot.render()
centre_plot.show()
```
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Centred-Graph.png?raw=true" width=80% alt="Example Centred Stacked Barchart created using this library.">
</p>
</details>


<details>
<summary>View normalised plot</summary>

#### Normalised Plot
```Python
import stackedbarplots

results_3 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_3 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]

normalised_plot = stackedbarplots.normalised(results_3, series_labels_3, title="Example normalised plot.")
normalised_plot.render()
normalised_plot.show()
```
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Normalised-Graph.png?raw=true" width=80% alt="Example Normalised Horizontal Stacked Barchart created using this library.">
</p>
</details>


<details open>
<summary>View normalised centred plot</summary>

#### Normalised Centred Plot
```Python
import stackedbarplots

results_4 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_4 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]

normalised_centred_plot = stackedbarplots.normalised_centred(results_4, series_labels_4, title="Example normalised centred plot.")
normalised_centred_plot.render()
normalised_centred_plot.show()
```
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Normalised-Centred-Graph.png?raw=true" width=80% alt="Example Normalised Centred Stacked Barchart created using this library.">
</p>
</details>

## Design features

The Python-Stacked-Barplots library supports several plot features that may be useful and/or relevant in a social sciences context. An overview of features supported by this library are given below. It is notable that as this library builds on the Python library matplotlib, all matplotlib styles can also be applied to plots created from this library.

<details>
<summary>Plot bars and layout</summary>
<ul>
    <li>Horizontal stacked bars with basic, normalised, and normalised-centred layouts</li>
    <li>Sort categories and series by value, or specify a custom order</li>
    <li>Adjust bar alignment to control how bars are positioned in the plot</li>
    <li>Custom bar colours, including colour gradients</li>
    <li>Optional bar value labels with custom formatting</li>
</details>

<details>
<summary>Text and font</summary>
<ul>
    <li>Plot title and subtitle</li>
    <li>Labels for axes</li>
    <li>Adjustable font size and colour for all plot text</li>
    <li>Custom formatting for all numerical labels (e.g., bar value labels, category ticks), including custom rounding and units (e.g., 5.5 -> 6 %)</li>
    <li>Auto colour inversion for bar value labels placed on similar-coloured bar</li>
    <li>Customisable font family (default <a href="https://www.dafont.com/liberation-sans.font">Liberation Sans</a>)</li>
</ul>
</details>

<details>
<summary>Plot legend</summary>
<ul>
    <li>Legend placement can be horizontally above or below the plot, or vertically to the right of the plot</li>
    <li>Custom legend font family, colour, size, padding, etc.</li>
    <li>Custom legend markers (default square)</li>
    <li>Legend columns can be fixed</li>
    <li>Legend border and background can also be set</li>
</ul>
</details>

<details>
<summary>Vertical line</summary>
<p>A vertical line, set at 0 on the horizontal axis, can be displayed to improve readability, particularly for centred plots. The vertical line's colour, style, and z-order (i.e., if is displayed in front or behind plottd bars) can be set, and is set by default for centred plots. </p>
</details>

## Example Custom Plots

<details>
<summary>Per capita meat consumption in the United States (basic plot)</summary>
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Example-Graph-3.png?raw=true" width=80%>
</p>

```Python
import stackedbarplots

results = {
    "1980": [26.42, 33, 47.39], 
    "1990": [39.61, 28.53, 43.60], 
    "2000": [47.90, 29.87, 43.98],
    "2010": [51.14, 28.10, 38.8],
    "2020": [57.29, 29.88, 37.07]
}
series_labels = ["Poultry", "Pork", "Beef"]

custom_colours = stackedbarplots.ColourGradient()
custom_colours.set_colour_gradient_list([
    (92, 128, 186),
    (241, 137, 87),
    (213, 81, 83)
])
meat_plot = stackedbarplots.basic(results, series_labels, bar_colours=custom_colours)

meat_plot.set_fig_style(title="Per capita meat consumption in the United States", subtitle="Average per capita meat availability, measured in kilograms per year. This data does not account for consumption-level waste, and therefore actual per capita intake will be slightly lower than meat availability. See https://ourworldindata.org/grapher/per-capita-meat-usa.")

meat_plot.set_legend_style(show=True)
meat_plot.set_bar_val_label_style(format="{0:.2f} kg")
meat_plot.set_axis_style(x_axis_format="{0:.0f} kg")
meat_plot.set_axis_title_style(y_label="Survey year", x_label="Meat type")

meat_plot.render()
meat_plot.show()
```
</details>


<details>
<summary>Trust in Country's Parliament (centred plot)</summary>
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Trust-Parliamnet-Fig.png?raw=true" width=80%>
</p>

```Python
import stackedbarplots

results = {
    "United Kingdom": [14.9, 7.2, 10.7, 13.0, 10.8, 16.2, 12.1, 7.9, 4.9, 1.3, 1.0],
    "France":         [13.8, 3.8,  9.4, 11.8, 10.6, 22.6, 10.9, 9.3, 5.6, 0.8, 1.5],
    "Germany":        [11.3, 4.5,  6.4, 10.5,  9.8, 16.2, 11.6,12.7,11.5,3.5,2.3],
    "Italy":          [10.4, 5.0,  8.1, 11.3, 14.4, 17.5, 14.8,10.6,5.9,1.0,1.2],
    "Spain":          [14.9, 4.3,  6.4,  9.3, 10.8, 20.9, 12.4,10.4,7.5,1.3,1.7]
}
series_labels = ["No trust at all","1","2","3","4","5","6","7","8","9","Complete trust"]

centre_plot = stackedbarplots.centred(results, series_labels, title="Trust in Country's Parliament", subtitle="European Social Survey Round 11. Respondent counts derived from published percentages and sample sizes. ESS round 11 - 2023. Social inequalities in health, Gender in contemporary Europe.")

centre_plot.set_legend_style(show=True)
centre_plot.set_bar_val_label_style(format="{0:.0f}%")
centre_plot.set_axis_style(x_axis_format="{0:.0f}%")
centre_plot.set_fig_style(sorted="lhlf-asc")

centre_plot.render()
centre_plot.show()
```
</details>


<details open>
<summary>Distribution of population between different poverty lines (normalised plot)</summary>
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Pop-Lines-Dist-Fig.png?raw=true" width=80%>
</p>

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
poverty_plot.set_fig_style(title="Distribution of population between different poverty lines",subtitle="This data is adjusted for inflation and differences in living costs between countries. See https://ourworldindata.org/grapher/distribution-of-population-between-different-poverty-thresholds-stacked-bar.")

poverty_plot.render()
poverty_plot.show()
```
</details>


<details>
<summary>Satisfaction with the quality of NHS care, the range of treatments, and time waiting for care (normalised centred)</summary>
<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/NHS-Satisfaction-Fig.png?raw=true" width=80%>
</p>

```Python
import stackedbarplots

results = {"Quality of care":[476, 233, 224],
                   "Range of treatments": [448, 233, 252],
                   "Time to GP appointment": [215, 140, 578],
                   "Time to hospital appointment": [131, 205, 606],
                   "Time in A&E": [112, 168, 644]}
series_labels = ["Very/quite satisfied", "Neither satisfied nor dissatisfied", "Very/quite dissatisfied"]

custom_colours = stackedbarplots.ColourGradient()
custom_colours.set_colour_gradient_list([
    (99, 179, 93),
    (224, 224, 224),
    (255, 110, 110)
])

norm_plot_centre = stackedbarplots.normalised_centred(results, series_labels, bar_colours=custom_colours)

norm_plot_centre.set_fig_style(title="Satisfaction with the quality of NHS care, the range of treatments, and time waiting for care",
                                subtitle="Public satisfaction with the NHS and social care in 2024. Source: The King's Fund and Nuffield Trust analysis of NatCen's BSA survey data.")
norm_plot_centre.set_bar_val_label_style(format="{0:.1f}%", expel_squeezed_ends=True, hide_squeezed="inner-only")
norm_plot_centre.set_legend_style(show=True)
norm_plot_centre.set_axis_title_style(x_label="Percentage of respondents")
norm_plot_centre.set_axis_style(x_lim=(-80, 80), step=20)

norm_plot_centre.render()
norm_plot_centre.show()
```
</details>
















## Technical Implementation
* Written in Python 3.14. Tested and runs on version 3.10 minimum.
* Written in pure python and minimal dependencies.
* Open to collaboration: create new and accessible style configurations easily.
* Written with Pylint following (where sensible) the Google-style documentation.

<hr>

<p align="center">
    <img src="https://github.com/14henderson/Python-Stacked-Barplots/blob/main/readmefigures/Author-Banner.png?raw=true" width=100% alt="Banner with author picture and short bio.">
</p>

Copyright (c) 2026 Niklas Henderson