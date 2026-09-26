import os

from PyQt6.QtCore import QEasingCurve
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

# Easing curve as approximated cubic bezier
# Calculated using Least squares regression
# from https://github.com/zz85/cubic-bezier-approximations/blob/d1d42b672d11e03e60a9d1a6ca3c0b1d5748d6d8/easing.js#L70

interpolations_map = {
# Easing Curve type : bezier curve approximation (see above)
  QEasingCurve.Type.Linear : [0,0,1,1],
  QEasingCurve.Type.InQuad : [ 0.26, 0, 0.6, 0.2 ],
  QEasingCurve.Type.OutQuad : [ 0.4, 0.8, 0.74, 1 ] ,
  QEasingCurve.Type.InOutQuad : [ 0.48, 0.04, 0.52, 0.96 ] ,
  QEasingCurve.Type.OutInQuad : None,
  QEasingCurve.Type.InCubic : [ 0.4, 0, 0.68, 0.06 ],
  QEasingCurve.Type.OutCubic : [ 0.32, 0.94, 0.6, 1 ],
  QEasingCurve.Type.InOutCubic : [ 0.66, 0, 0.34, 1 ],
  QEasingCurve.Type.OutInCubic : None ,
  QEasingCurve.Type.InQuart : [ 0.52, 0, 0.74, 0 ],
  QEasingCurve.Type.OutQuart :  [ 0.26, 1, 0.48, 1 ],
  QEasingCurve.Type.InOutQuart :  [ 0.76, 0, 0.24, 1 ],
  QEasingCurve.Type.OutInQuart : None,
  QEasingCurve.Type.InQuint : [ 0.64, 0, 0.78, 0 ],
  QEasingCurve.Type.OutQuint : [ 0.22, 1, 0.36, 1 ],
  QEasingCurve.Type.InOutQuint : None,
  QEasingCurve.Type.OutInQuint :  None ,
  QEasingCurve.Type.InSine : [ 0.32, 0, 0.6, 0.36 ],
  QEasingCurve.Type.OutSine : [ 0.4, 0.64, 0.68, 1 ],
  QEasingCurve.Type.InOutSine : [ 0.36, 0, 0.64, 1 ],
  QEasingCurve.Type.OutInSine : None,
  QEasingCurve.Type.InExpo : [ 0.66, 0, 0.86, 0 ] ,
  QEasingCurve.Type.OutExpo :  [ 0.14, 1, 0.34, 1 ],
  QEasingCurve.Type.InOutExpo : [ 0.84, -0.12, 0.16, 1.0 ],
  QEasingCurve.Type.OutInExpo : None,
  QEasingCurve.Type.InCirc : [ 0.54, 0, 1, 0.44 ],
  QEasingCurve.Type.OutCirc : [ 0, 0.56, 0.46, 1 ],
  QEasingCurve.Type.InOutCirc : [ 0.88, 0.14, 0.12, 0.86 ],
  QEasingCurve.Type.OutInCirc : None
} 


width = 32
height = 32

stroke_width = 4

steps = 50
x = np.linspace(0, width, steps)

cmap = matplotlib.colormaps.get_cmap('viridis_r')

output_dir = r"C:\Users\Valentin\Downloads\interpolation icons\0dde166afadc2b2fee8906b15cebe0d2-9ecae6dba43ef2740a2353e9cf6b13a34dec40b8\output_svg"


svg_template = """
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
  <linearGradient id="easingGradient">
      {stops}
  </linearGradient>

  <path
    d="{path}"
    fill="none"
    stroke="url(#easingGradient)"
    stroke-width="4"
    stroke-linecap="round"
    stroke-linejoin="round"
    transform="translate(2, 2)"
    />
</svg>
"""

svg_template_visual_debug = """
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
  <linearGradient id="easingGradient">
      {stops}
  </linearGradient>

  <path
    d="{path_ctrl_pts}"
    style="fill:none;stroke-width:{stroke_width};stroke-linecap:round;stroke-linejoin:round;stroke:url(#easingGradient)" 
    transform="translate(2, 2)"
    />

    <path
    d="{path_segmentize}"
    fill="none"
    stroke="url(#easingGradient)"
    stroke-width="4"
    stroke-linecap="round"
    stroke-linejoin="round"
    transform="translate(2, 2)"
    />
</svg>
"""
#   <stop offset="0%" stop-color="#11d9ee" />
#   <stop offset="100%" stop-color="#ee2611" />

svg_template_black = """
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
  <path
    d="{path}"
    style="fill:none;stroke-width:{stroke_width};stroke-linecap:round;stroke-linejoin:round;stroke:#212121" 
    transform="translate(2, 2)"
    />
</svg>
"""


for interpolation in interpolations_map.keys():

    # Shape of the curve
    curve = QEasingCurve(interpolation)


    control_points =  interpolations_map.get(interpolation, None)
    
    if( curve.type() == QEasingCurve.Type.InSine ): print(control_points)
    path_ctrl_pts = ""
    if control_points is not None:
        #use bezier approximation for better scaling and reduce outputted file size 
      c_x1, c_y1, c_x2, c_y2 = control_points
      if( curve.type() == QEasingCurve.Type.InSine ): print(c_x1, c_y1, c_x2, c_y2)
      path_ctrl_pts = "M 0 {height} C {c_x1} {c_y1}, {c_x2} {c_y2}, {width} 0"
      path_ctrl_pts = path_ctrl_pts.format(height=height,
                          width=width,
                          c_x1=round(c_x1 * width, 3),
                          c_y1=round(height - (c_y1 * height) ,3),
                          c_x2=round(c_x2 * width, 3),
                          c_y2=round(height - (c_y2 * height), 3))
      path = path_ctrl_pts
    else:
      if( curve.type() == QEasingCurve.Type.InSine ): print("should not fallback ?")
      x = np.linspace(0, width, steps)
      y = [ height - ((height) * curve.valueForProgress(i/width)) for i in x]
      points = [(x, y) for x, y in zip(x, y)]
      path_segmentize = f"M {points[0][0]} {points[0][1]}"
      for i, j in points[1:]:
          path_segmentize += f" L {i} {j}"
      path = path_segmentize

    
    # if( curve.type() == QEasingCurve.Type.InSine ): print(path)


    # Colors of the curve
    x_half_step = np.linspace(0, width, steps//6)
    offset_value = [ curve.valueForProgress(i/width) for i in x_half_step]
    stops = [f"<stop offset=\"{abs(round(offset*100, 3))}%\" stop-color=\"{matplotlib.colors.to_hex(cmap(offset))}\" />" for offset in offset_value]
    stops = "\n".join(stops)
    
    svg = svg_template.format(width=width+stroke_width,
                              height=height+stroke_width,
                              # path_ctrl_pts=path_ctrl_pts,
                              # path_segmentize=path_segmentize,
                              path=path,
                              stops=stops,
                              stroke_width=stroke_width)

    # svg = svg_template_black.format(width=width+stroke_width,
    #                                 height=height+stroke_width,
    #                                 path=path,
    #                                 stops=stops,
    #                                 stroke_width=stroke_width)

    output_path = os.path.join(output_dir, f"{interpolation.name}.svg")
    with open(output_path, mode="w") as f:
        f.write(svg)

# # Visual control
# x = np.linspace(0, 1, 100)
# for interpolation in interpolations_map.keys():
#     y = [QEasingCurve(interpolation).valueForProgress(t) for t in x]
#     plt.plot(x, y, label=interpolation.name)
#     plt.axis([0, 1, 0, 1])

#     plt.axis('equal')
#     plt.savefig(f"/home/valentin/Documents/plugin-animation-interpolation-expressions/scripts/output_png/{interpolation.name}.png")
#     plt.clf()
