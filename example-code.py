import stackedbarplots

#Example Basic Plot
results = {"Category 1": [10, 5, 3, 11], "Category 2": [4, 2, 9, 12], "Category 3": [11, 12, 3, 4]}
series_labels = ["Series 1", "Series 2", "Series 3", "Series 4"]

basic_plot = stackedbarplots.basic(results, series_labels, title="Example basic plot.")
basic_plot.render()
basic_plot.show()


#Example Centered Plot
results_2 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_2 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]
center_plot = stackedbarplots.centred(results_2, series_labels_2, title="Example centred plot.")
center_plot.render()
center_plot.show()


#Example Normalised Plot
results_3 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_3 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]
normalised_plot = stackedbarplots.normalised(results_3, series_labels_3, title="Example normalised plot.")
normalised_plot.render()
normalised_plot.show()


#Example Normalised Centred Plot
results_4 = {"Category 1": [10, 5, 3, 11, 5], "Category 2": [4, 2, 9, 12, 3], "Category 3": [11, 12, 3, 4, 2]}
series_labels_4 = ["Series 1", "Series 2", "Series 3", "Series 4", "Series 5"]
normalised_centred_plot = stackedbarplots.normalised_centred(results_4, series_labels_4, title="Example normalised centred plot.")
normalised_centred_plot.render()
normalised_centred_plot.show()


#Example Custom Plot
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