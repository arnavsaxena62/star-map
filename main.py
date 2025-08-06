import pickle as pk
import numpy as np
from vispy import scene, app
from loader import Star

with open('stars.pickle', 'rb') as star_file:
    star_array = pk.load(star_file)

star_coords = np.array([star.vector for star in star_array])
star_colors = np.array([
    [r / 255, g / 255, b / 255, 1.0]  # Normalize RGB and add alpha = 1.0
    for r, g, b in [star.color for star in star_array]
])


canvas = scene.SceneCanvas(keys='interactive', show=True, bgcolor='black')
view = canvas.central_widget.add_view()
view.camera = 'turntable'  

star_marker = scene.visuals.Markers()
star_marker.set_data(
    star_coords,              
    size=3,                   
    face_color=star_colors,       
    edge_width=0
)

view.add(star_marker)

app.run()
