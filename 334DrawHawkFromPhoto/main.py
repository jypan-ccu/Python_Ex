
# https://www.mobilefish.com/services/record_mouse_coordinates/record_mouse_coordinates.php

#Image width = 584 px
#Image height = 410 px
#Number of coordinates = 80

point_strs = """
334,150
348,153
358,167
359,181
379,181
407,181
439,171
474,164
495,164
516,163
537,150
554,136
568,125
568,142
558,157
541,167
523,174
544,174
561,167
544,181
516,188
534,198
565,205
544,216
512,206
561,233
540,240
502,227
495,230
523,258
509,268
495,265
488,279
470,272
460,268
439,279
411,293
352,293
323,279
278,293
240,290
208,290
187,290
257,265
215,261
197,237
180,241
173,227
159,234
141,223
131,212
121,199
117,181
103,191
96,174
79,160
51,157
44,149
85,132
33,125
103,111
30,90
23,80
107,93
47,59
40,48
124,83
61,45
54,31
138,76
145,73
100,37
96,20
169,83
141,48
138,38
194,97
215,97
236,129
309,171
""".split('\n')
max_x = 600; max_y = 400

pt_x = []; pt_y = []

for s in point_strs:
  if s :
    x, y = s.split(',')
    pt_x.append(int(x)-max_x/2)
    pt_y.append(-int(y)+max_y/2)

import turtle
screen = turtle.Screen()
t = turtle.Turtle()
screen.setup(width=max_x, height=max_y)
t.color('red', 'yellow')
t.penup(); t.goto(pt_x[0],pt_y[0]); t.pendown()
t.begin_fill()
for x, y in zip(pt_x, pt_y):
  t.goto(x,y)
t.goto(pt_x[0],pt_y[0])
t.end_fill()
screen.exitonclick()


