define sakura_points = 0 # var_1
define mirai_points = 0 # var_2
define sakura_b_points = 0 # var_3

# PANDAPENGUINS intro, plays every time someone runs the game
label splashscreen:
    scene black with effect_0
    pause 0.2

    scene white with effect_1
    pause 1.5

    play sound flashc_22
    show bg rogorogo with effect_10
    pause 2.850

    hide bg rogorogo with effect_10
    scene black with effect_10

    return

label start:
    # ;/////////////////////////////////////////
    # ;THE ADVENTURE BEGINS HERE!

    stop music fadeout 3.5

    jump hajime

    label hajime:                                   # *hajime
        scene black with effect_2                   # bg black,2

        pause 2.0                                   # delay 2000
        stop music                                  # bgmstop
        scene bg haikei-sora4-2 with effect_10      # bg "image\haikei-sora4-2.jpg",10
        pause 1.5                                   # delay 1500

        call screen cinematic_screen( 
                _("The asphalt sputtered in the midday heat ...")
            )
        hide screen cinematic_screen
        
        call screen cinematic_screen(
                _("... and when I looked up, the sunlight\n    speared my eyes ...")
            )
        hide screen cinematic_screen
        
        call screen cinematic_screen(
                _("... and everything was hazy all around\n    me ...")
            )
        hide screen cinematic_screen

        call screen cinematic_screen(
                _("... and my legs were aching and burning ...")
            )
        hide screen cinematic_screen

        call screen cinematic_screen(
                _("... and I kept running away from something\n    frantically ...")
            )
        hide screen cinematic_screen

        call screen cinematic_screen(
                _("... and it just kept coming closer and\n    closer ...")
            )
        hide screen cinematic_screen

        # this part didn't appears in the original game
        if _preferences.language == 'jp':
            # skip
            pass
        else:
            call screen cinematic_screen(
                    _("... on a miserably hot summer day ...")
                )
            hide screen cinematic_screen

        # one extra line for russian translation
        if _preferences.language == 'ru':
            call screen cinematic_screen(
                    _("... И помнил лишь тот жаркий летний день ...")
                )
            hide screen cinematic_screen
        
        call screen cinematic_screen(
                _("... on that summer day ...")
            )
        hide screen cinematic_screen

        scene black with effect_10                  # bg black,10



        pause 1.5                                   # delay 1500
        scene bg title3-2 with effect_10            # bg "image\title3-2.jpg",10
        pause 2.0                                   # wait 2000

        jump day1

        return

    return
