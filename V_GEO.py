import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots



print('*****************GEO******************')


#df = px.data.gapminder()
#fig = px.choropleth (df , locations= 'iso_alpha',color='lifeExp', hover_name='country',
 #                    animation_frame= 'year' , title='Life Expectency by country')
#fig.update_layout(title_font_size = 18)
#fig.show()


print('*****************GPS*****************')



df = px.data.gapminder()#.query('year == 2007')        
                                                      
fig = px.scatter_geo(   df ,     locations='iso_alpha'  ,   color= 'continent' ,    hover_name='country',
                     
                             #'natural earth'
      size= 'pop' ,  projection='orthographic'  , animation_frame='year' , title='Global population TO 2007',)

fig.update_layout(title_font_size = 18)
fig.show()


fig.write_html('interactive_scatter.html')