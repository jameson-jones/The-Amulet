# Effects, transforms and screens used by the story.

init python:
    import re
    renpy.music.register_channel("amb", mixer="sfx", loop=True)
    renpy.music.register_channel("amb2", mixer="sfx", loop=True)
    config.overlay_screens.append("vig")

default vig_on = False

define journal = Character(None, what_font="fonts/DejaVuSerif-Italic.ttf", what_color="#e6d6a2")

define flash_w = Fade(0.05, 0.0, 0.7, color="#ffffff")
define flash_r = Fade(0.05, 0.0, 0.9, color="#a00000")

## ---- overlays -------------------------------------------------------------
image fog:
    "gfx/fx/fog.png"
    alpha 0.55
    block:
        xpos 0
        linear 90.0 xpos -1920
        repeat

image dust = SnowBlossom("gfx/fx/mote.png", count=30, border=50, xspeed=(-20, 20), yspeed=(8, 28), start=0, fast=True, horizontal=False)
image rain = SnowBlossom("gfx/fx/rain.png", count=170, border=50, xspeed=(-260, -180), yspeed=(1500, 2000), start=0, fast=True, horizontal=False)

image glow_fire:
    "gfx/fx/glow_fire.png"
    alpha 0.55
    block:
        linear 0.18 alpha 0.85
        linear 0.22 alpha 0.5
        linear 0.12 alpha 0.75
        linear 0.25 alpha 0.55
        repeat

image glow_lamp:
    "gfx/fx/glow_lamp.png"
    alpha 0.5
    block:
        linear 0.6 alpha 0.7
        linear 0.7 alpha 0.45
        repeat

image red_glow:
    "gfx/fx/glow_red.png"
    alpha 0.25
    block:
        ease 1.2 alpha 0.85
        ease 1.2 alpha 0.25
        repeat

image glow_blue:
    "gfx/fx/glow_blue.png"
    alpha 0.0
    linear 0.6 alpha 0.95
    block:
        ease 0.5 alpha 0.6
        ease 0.5 alpha 0.95
        repeat

image journal_dim = Solid("#000000a0")
image blueprint = "gfx/keys/blueprint.png"

screen vig():
    zorder -5
    if vig_on:
        add "gfx/fx/vignette.png"

## ---- camera + sprite motion ---------------------------------------------------
transform slow_push:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.0
    linear 40.0 zoom 1.12

transform run_cam:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.12
    block:
        linear 0.16 xoffset 12 yoffset 8
        linear 0.16 xoffset -12 yoffset -6
        repeat

transform bench_push:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.0
    linear 3.0 zoom 1.7

transform ending_push:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.0
    linear 30.0 zoom 1.1

transform spot(x=0.5, y=0.9, z=1.0):
    anchor (0.5, 1.0)
    pos (x, y)
    zoom z

transform breathe:
    block:
        ease 1.8 yoffset -8
        ease 1.8 yoffset 0
        repeat

transform loom:
    linear 6.0 yoffset 70

transform memory:
    alpha 0.42

transform walk_across(a, b, t=4.0, y=0.9, z=1.0):
    anchor (0.5, 1.0)
    pos (a, y)
    zoom z
    parallel:
        linear t xpos b
    parallel:
        block:
            linear 0.25 yoffset -10
            linear 0.25 yoffset 0
            repeat

transform dash_across:
    anchor (0.5, 1.0)
    pos (-0.2, 0.95)
    zoom 1.1
    linear 0.55 xpos 1.2

transform approach(x=0.5, z=1.1):
    anchor (0.5, 1.0)
    pos (x, 0.95)
    zoom 0.35
    alpha 0.0
    parallel:
        linear 0.6 alpha 1.0
    parallel:
        linear 4.0 zoom z
    parallel:
        block:
            linear 0.4 yoffset -9
            linear 0.4 yoffset 0
            repeat

transform stagger:
    anchor (0.5, 1.0)
    pos (0.5, 0.95)
    zoom 1.25
    linear 0.25 xpos 0.6
    linear 0.25 xpos 0.42
    linear 0.25 xpos 0.62
    linear 0.4 xpos 0.5

## ---- text cards ---------------------------------------------------------------
transform card_fade(d):
    alpha 0.0
    linear 1.2 alpha 1.0
    pause (d - 2.4)
    linear 1.2 alpha 0.0

screen card(txt, dur=4.0):
    zorder 200
    text txt xalign 0.5 yalign 0.5 size 68 color "#cfc6b4" text_align 0.5 xmaximum 1500 font "fonts/DejaVuSerif.ttf" at card_fade(dur)

transform ending_fade:
    alpha 0.0
    pause 1.5
    linear 2.0 alpha 1.0

screen ending_title(title):
    zorder 200
    text title xalign 0.5 yalign 0.9 size 96 bold True color "#d9c9a8" outlines [(4, "#000000", 0, 0)] font "fonts/DejaVuSerif-Bold.ttf" at ending_fade

## ---- timed decision (20 seconds, then the wolves catch you) ------------------------
screen timed_choice(question, options, seconds=20.0):
    modal True
    zorder 150
    style_prefix "choice"
    timer seconds action Return(None)
    bar value AnimatedValue(0.0, 1.0, delay=seconds, old_value=1.0):
        xsize 1500
        ysize 22
        xalign 0.5
        ypos 40
        left_bar Solid("#b00000")
        right_bar Solid("#2a0000")
        thumb None
    vbox:
        xalign 0.5
        yalign 0.42
        spacing 28
        for cap, val in options:
            textbutton cap action Return(val)
    window:
        style "window"
        text question style "say_dialogue"

## ---- the key shape (page 15) ----------------------------------------------------------
screen key_choice(question, order):
    modal True
    zorder 150
    add Solid("#000000b0")
    grid 2 2:
        xalign 0.5
        yalign 0.33
        spacing 50
        for k in order:
            imagebutton:
                id "key_" + k
                idle Transform("gfx/keys/key_%s.png" % k, alpha=0.7)
                hover "gfx/keys/key_%s.png" % k
                action Return(k)
    window:
        style "window"
        text question style "say_dialogue"
