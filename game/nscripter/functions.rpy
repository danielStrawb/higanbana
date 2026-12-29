# load priority
init offset = 1

init 1 python:
    say_yadj = ui.adjustment()
    _say_last_what = None

    if not hasattr(persistent, "sprite_hq"):
        persistent.sprite_hq = False

    renpy.register_shader("custom.red_to_alpha", variables="""
        uniform vec4 u_renpy_solid_color;
    """, fragment_450="""
        gl_FragColor = vec4(gl_FragColor.r);
    """)

    renpy.register_shader("custom.despill_green", variables="""
        uniform float u_despill_strength;
    """, fragment_450="""
        vec4 c = gl_FragColor;
        float max_rb = max(c.r, c.b);
        if (c.g > max_rb) {
            float spill = (c.g - max_rb) * u_despill_strength;
            c.g -= spill;
            c.r = min(1.0, c.r + spill * 0.25);
            c.b = min(1.0, c.b + spill * 0.15);
        }
        gl_FragColor = c;
    """)

    def sprite_from_sheet(path, invert_mask=True, width=None, height=None, inset=1, despill=0.85):
        w, h = renpy.image_size(path)
        half_w = w // 2

        src_w = max(1, half_w - inset * 2)
        base_rect = (inset, 0, src_w, h)
        mask_rect = (half_w + inset, 0, src_w, h)

        base = Crop(base_rect, path)
        if despill > 0.0:
            base = Transform(base, shader="custom.despill_green", u_despill_strength=despill)

        mask = Crop(mask_rect, path)
        if invert_mask:
            mask = Transform(mask, matrixcolor=InvertMatrix(1.0))

        result = AlphaMask(base, Transform(mask, shader="custom.red_to_alpha"))

        if width is not None or height is not None:
            if width is not None and height is None:
                height = int(round(h * (width / float(src_w))))
            elif height is not None and width is None:
                width = int(round(src_w * (height / float(h))))
            result = Transform(result, size=(width, height))

        return result

    def sprite_variant(orig_path, hq_path, target_size=None, invert_mask=True, inset=1, despill=0.85):
        path = hq_path if persistent.sprite_hq and hq_path else orig_path
        w, h = target_size if target_size is not None else (None, None)
        return sprite_from_sheet(
            path,
            invert_mask=invert_mask,
            width=w,
            height=h,
            inset=inset,
            despill=despill,
        )

    def sprite_dynamic(orig_path, hq_path, target_size=None, invert_mask=True, inset=1, despill=0.85):
        def _render(st, at):
            return sprite_variant(
                orig_path,
                hq_path,
                target_size=target_size,
                invert_mask=invert_mask,
                inset=inset,
                despill=despill,
            ), 0.1
        return DynamicDisplayable(_render)

# say screen adjustments
screen say(who, what):
    python:
        global _say_last_what
        if what != _say_last_what:
            say_yadj.value = 0.0
            _say_last_what = what

    $ sb_width = 12 if (renpy.variant("touch") or renpy.variant("small")) else 6
    $ vp_width = max(80, gui.dialogue_width - sb_width - 10)
    $ who_height = 24 if who is not None else 0
    $ vp_height = max(32, gui.textbox_height - int(gui.textbox_height * gui.dialogue_ypos) - who_height - 16)

    window:
        id "window"
        style "say_window"

        vbox:
            xpos gui.dialogue_xpos
            ypos gui.dialogue_ypos
            xsize gui.dialogue_width
            spacing 4

            if who is not None:
                text who id "who" xpos 0 xanchor 0

            hbox:
                spacing 10
                xsize gui.dialogue_width
                ysize vp_height

                fixed:
                    xsize vp_width
                    ysize vp_height
                    clipping True

                    viewport:
                        id "say_viewport"
                        style_prefix "say_viewport"
                        xsize vp_width
                        ysize vp_height
                        yadjustment say_yadj
                        mousewheel True
                        draggable True
                        scrollbars None

                        text what id "what" xpos 0 xanchor 0 xmaximum vp_width xfill True

                vbar:
                    style "say_viewport_vscrollbar"
                    adjustment say_yadj
                    xsize sb_width
                    ysize vp_height

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

# choice menu in a style of nscripter - inside dialogue box
screen choice(items):
    zorder 100
    modal True

    window:
        style "choice_window"

        vbox:
            style "choice_vbox"
            for i in items:
                textbutton i.caption:
                    style "choice_button"
                    text_style "choice_button_text"
                    action i.action

style say_window is window:
    xalign 0.5
    xsize 640
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Frame("gui/higanbana/textbox.png", 12, 12, 12, 12)
    padding (0, 0)

style say_viewport_vscrollbar is vscrollbar:
    unscrollable "hide"
    base_bar Solid("#3b232480")
    thumb Solid("#d4a878cc")
    hover_thumb Solid("#f0cba0e6")
    top_gutter 2
    bottom_gutter 2

style choice_window is window:
    xalign 0.5
    xsize 640
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background None
    padding (28, 14)

style choice_vbox:
    xalign 0.0
    yalign 0.0
    xmaximum gui.dialogue_width
    spacing 6

style choice_button:
    background None
    font gui.text_font
    xpadding 4
    ypadding 2
    xfill True

style choice_button_text:
    font gui.text_font
    color "#d0d0d0"
    hover_color "#ffcc44"
    outlines []
    size gui.text_size
    xalign 0.0
    textalign 0.0

screen cinematic_screen(text_to_show):
    zorder 100
    modal True

    # Управляем медленной печатью через id текстового поля
    default text_done = False

    # Пропуск печати по Enter / KP_Enter / Space (если текст ещё печатается)
    # и выход по Return(), когда текст уже допечатан
    key "K_RETURN" action If(
        renpy.get_widget("cinematic_screen", "cinematic_text") and not text_done,
        Function(renpy.restart_interaction),
        Return()
    )
    key "K_KP_ENTER" action Return()

    window:
        background "#5050507c"
        xalign 0.5
        yalign 0.5

        xminimum 1.0
        xmaximum 1.0

        ysize 160
        yfill True

        has vbox:
            xalign 0.5
            yalign 0.5
            xmaximum 0.95

            hbox:
                xalign 0.0
                spacing 10

                text text_to_show:
                    id "cinematic_text"
                    xalign 0.0
                    text_align 0.0
                    size 17
                    color "#ffffff"
                    slow_cps 45

    button:
        xfill True
        yfill True
        action Return()

# preferences menu override
# added language select and sprite quality switch
screen preferences():

    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

                vbox:
                    style_prefix "radio"
                    label _("Language")
                    textbutton _("English (insani.org)") action Language(None)
                    textbutton _("Русский (WE ARE THE GREAT)") action Language("ru")
                    textbutton _("Japanese (PANDAPENGUINS)") action Language("jp")

                vbox:
                        style_prefix "radio"
                        label _("Sprites")
                        textbutton _("Original") action SetField(persistent, "sprite_hq", False)
                        textbutton _("Upscaled") action SetField(persistent, "sprite_hq", True)

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Text Speed")

                    bar value Preference("text speed")

                    label _("Auto-Forward Time")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"