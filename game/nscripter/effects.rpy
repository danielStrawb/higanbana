# transition effects in a style of nscripter (WIP)
define shutter_right = ImageDissolve("images/masks/shutter_right_to_left.png", 1.5, ramplen=32)
define shutter_left = ImageDissolve("images/masks/shutter_left_to_right.png", 1.5, ramplen=32)

define shutter_top = ImageDissolve("images/masks/shutter_bottom_to_top.png", 1.5, ramplen=32)
define shutter_bottom = ImageDissolve("images/masks/shutter_top_to_bottom.png", 1.5, ramplen=32)

define effect_0 = None
define effect_1 = None
define effect_2 = Fade(1.0, 0.0, 1.0)

define effect_3 = shutter_left
define effect_4 = shutter_right

define effect_5 = shutter_top
define effect_6 = shutter_bottom

define effect_8 = dissolve
define effect_10 = dissolve

# positioning
define soft_right = right
define soft_left = left

# colors
image white = "#fff"