label day2:
    label evn1: # *evn1

        scene bg higanbana4 with effect_10      # bg "image\higanbana4.jpg",10

        show day 2nd at right with effect_6     # lsp 0,":c;day\2nd.jpg",250,370

                                                # print 6

        pause 2.0                               # delay 2000

                                                # csp-1

        scene white with effect_2 # bg white,2
        play music tamsu03r # bgm "sound\tamsu03r.ogg"
        scene bg haikei-heya5 with effect_10# bg "image\haikei-heya5.jpg",10

        "Hmm, what should I do today?" # Hmm, what should I do today?\

        # if %4=0 goto *fourzero
        # if %4=1 goto *fourone
        if var_4 == 0:
            jump fourzero
        else:
            jump fourone

        return

    label fourone: # *fourone

        "Well, I DID finish off studying for Literature yesterday ..."
        "... but then again, I still have a bunch of assignments to do, so ..."

        jump souomotte # goto *souomotte

        return

    label fourzero: # *fourzero

        "Well, I didn't get a thing done yesterday, so ..."
        "... I'll really have to focus today."

        jump souomotte # goto *souomotte

        return

    label souomotte: # *souomotte

        "All right, homework it is."

        scene black with effect_10 # bg black,10
        pause 0.8 # delay 800

        scene bg haikei-heya5 with effect_10 # bg "image\haikei-heya5.jpg",10
        pause 0.5 # delay 500

        # <Souta>
        souta "Oh, man, my head hurts.  Time to take a little break ..."

        # if %5=1 goto *niwaiku

        # if %5=0 select "`Might as well find a vending machine.",*jihanki,"`Might as well check out the courtyard.",*niwaiku
        if var_5 == 1:
            jump niwaiku
        else:
            menu:
                "Might as well find a vending machine.":
                    jump jihanki
                "Might as well check out the courtyard.":
                    jump niwaiku

    label jihanki:      # *jihanki

        $ var_1 += 2    # add %1,2
        $ var_3 += 1    # add %3,1

        scene black with effect_4 # bg black,4

        scene bg haikei-rouka2-1 with effect_4 # bg "image\haikei-rouka2-1.jpg",4

        # <Souta>
        souta "What to buy, what to buy ..."
        "..."
        "... damn, everything's expensive!"
        "Why're the prices so jacked up, anyway?"
        "I mean, for 150 yen you get ... this tiny can of soda.  What a ripoff!"
        # <Souta>
        souta "Oh well, whatever ..."
        "I sigh with resignation and get out my coins."

        # TODO: Find why it doesnt works as it meant to be
        play music "audio/music/tam-n09r.ogg" # bgm "sound\tam-n09r.ogg"

        # <???>
        unknown "Hey, get me something too while you're at it."

        show sakura 11 at center with effect_10 # ld c,":a;tachie\sakura11.jpg",10

        # <Souta>
        souta "Oh ... you're ..."
        # <Sakura>
        sakura "That's right, it's me, Sakura Ayase!"
        # <Sakura>
        sakura "What a coincidence, eh, Souta?"
        # <Souta>
        souta "Um, and what business do you have with me, uh, ma'am?"
        show sakura 5 at center with effect_8 # ld c,":a;tachie\sakura5.jpg",8

        # <Sakura>
        sakura "Why are you being so FORMAL all the sudden, huh?"
        # <Sakura>
        sakura "Honestly, you're kinda making me want to throw up."
        # <Souta>
        souta "You MADE me talk like this yesterday because you're older than me, OR HAVE YOU FORGOTTEN ALREADY?!"
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "Oh, yeah, you're right.  Can we, uh, pretend that never happened?"
        # <Sakura>
        sakura "'cause, like, it kinda sorta feels really weird, if you know what I mean."
        "I DON'T KNOW WHAT YOU MEAN AT ALL."
        # <Sakura>
        sakura "Anyway, you're gonna get me a drink, right?"
        # <Souta>
        souta "Um, but I happen to be a high schooler?  And you happen to be a grown-up?"
        # <Sakura>
        sakura "But but but!  I'm an inpatient!  I don't have any money, I swear!"
        # <Sakura>
        sakura "So please, please, pretty please with a cherry on top?"
        "So THIS is how she gets away with childrens' fare on the subway, huh ..."
        # <Souta>
        souta "... oh, all right, I give up, fine."
        # <Souta>
        souta "So which one do you want, anyway?"
        # <Sakura>
        sakura "Woohoo!  I'm so excited!  It's been so long!"
        # <Sakura>
        sakura "Um, let's see ..."
        # <Sakura>
        sakura "... cola it is!"
        # <Souta>
        souta "Fine, fine ..."
        "I drop the coins into the machine, and reach to select the drink I want, but ..."
        play sound hit58_a noloop # dwave 0,"sound\hit58_a.wav"
        # ;�΂���I�I
        # TODO: earthquake effect
        # quake 2,200
        "Just as I'm about to hit the button, Sakura jams on not one, but TEN totally different buttons."
        # <Souta>
        souta "Hey!  What the HELL do you think you're doing, huh?!"
        # <Sakura>
        sakura "Randomly hitting ten buttons at once, of course, silly!"
        # <Souta>
        souta "I CAN SEE THAT!"
        "The problem here is that sure, one of the drinks that came out is a cola, but the other one is ... A PIPING HOT COFFEE."
        "IN THE MIDDLE OF A SWELTERING SUMMER, AT THAT."
        # <Sakura>
        sakura "Now then, I wonder which one is yours ...?"
        # <Sakura>
        sakura "Will it be boiling hot?  Will it be ice cold?  Only time will tell!"
        "WHAT THE HELL IS WRONG WITH YOU?!"
        # <Sakura>
        sakura "Here goes ...!"
        "... and then she reaches into the machine and produces a can with a grand flourish."
        # <Sakura>
        sakura "Lucky!  You get the cola!"
        # <Souta>
        souta "... thank you, God ..."
        "And I let out a huge sigh of relief."
        show sakura 5 at center with effect_8 # ld c,":a;tachie\sakura5.jpg",8

        # <Sakura>
        sakura "Ahaha, that's so weird, I was so sure I grabbed the hot coffee for you ..."
        "... WHY ... YOU ...!"
        # <Souta>
        souta "Sakura ... come over here for a second ..."
        show sakura 6 at center with effect_8 # ld c,":a;tachie\sakura6.jpg",8

        # <Sakura>
        sakura "Okay, what's up?"
        "I get up close to her, right next to one of her ears, and then ..."
        # <Souta>
        souta "MOCK MY GENEROSITY LIKE THAT AGAIN AND I'LL KILL YOU!"
        show sakura 18 at center with effect_8 # ld c,":a;tachie\sakura18.jpg",8
        # TODO: earthquake effect
        # quake 9,1500
        "I yell with every fiber of my being."
        # <Sakura>
        sakura "EEK!"
        "And I must admit, it's kind of satisfying to watch her jump out of her skin."
        show sakura 2 at center with effect_8 # ld c,":a;tachie\sakura2.jpg",8

        # <Sakura>
        sakura "W-what the heck, S-Souta ..."
        "Whoa.  Are those TEARS in her eyes?"
        # <Souta>
        souta "SHUT UP!  If you'd REALLY given me the hot coffee, I WOULD HAVE HELD YOU DOWN AND POURED IT DOWN YOUR NOSE."
        show sakura 12 at center with effect_8 # ld c,":a;tachie\sakura12.jpg",8

        # <Sakura>
        sakura "L-look, th-there's n-n-no need to get so angry, so ..."
        # ;�S�S�S�S�S�S�S�S�S�S�S�S�S\
        "I just glare back at her with all the hatred I can muster."
        # <Sakura>
        sakura "... ahaha ..."
        # <Sakura>
        sakura "H-hey, I'm really sorry ... didn't mean to ..."
        # <Sakura>
        sakura "C-come on, y-you know, e-e-everyone's got a mean streak somewhere ..."
        # <Souta>
        souta "..."
        "Uh, no, she's not getting off THAT easy.  Let's just keep glaring at her."
        show sakura 2 at center with effect_8 # ld c,":a;tachie\sakura2.jpg",8

        # <Sakura>
        sakura "Oh come ON!  You don't have to get so mad, do you now?!"
        # <Sakura>
        sakura "It's not even as if I gave you the coffee for real anyhow!"
        "This is surreal.  Why does SHE get to be mad at ME now?  AND HOW COME SHE'S CRYING?!"
        "WHAT THE HELL, MAN."
        show sakura 5 at center with effect_8 # ld c,":a;tachie\sakura5.jpg",8

        # <Sakura>
        sakura "I know that I pulled a pretty mean prank on you, and fine -- I'm sorry.  I really am."
        # <Sakura>
        sakura "But YOU, on the other hand, you're just beating up on a poor defenseless girl here!  HAVE YOU NO SHAME?!"
        "... oh God.  She really DOES have a flood of tears welling up in her eyes.  Damn it all, I'm telling you ..."
        # <Souta>
        souta "F-fine already!  My bad, my bad!"
        "Damn it, I'm so weak!  I fell for the oldest trick in the book!"
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        "Because now there's this sweet -- and therefore EVIL -- smile on her face."
        "Goddamn it ... I've been tricked ...!"
        # <Sakura>
        sakura "Okay, then as penance ... you have to hang out with me all day, got it?"
        # <Sakura>
        sakura "'cause then I'll forgive you."
        # <Souta>
        souta "WHAT?!  No way!"
        # <Sakura>
        sakura "SHUT UP!  YOU GOT NO CHOICE!"
        # TODO: earthquake effect
        # quake 4,300
        "Now she's grabbed my arm and started tugging at me furiously.  Damn, she's strong."
        # <Souta>
        souta "Whoa!"
        # <Souta>
        souta "Hey, cut that out!  Where exactly are you trying to drag me now?"
        # <Sakura>
        sakura "Oh, c'mon, just out to the courtyard, that's all, I promise!"

        scene black with effect_4 # bg black,4

        scene bg haikei-niwa2-1 with effect_4 # bg "image\haikei-niwa2-1.jpg",4

        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8
        # <Souta>
        souta "For crying out loud ... I'm busy right now, okay?"
        # <Sakura>
        sakura "How is that possible?  You're on summer break, and you're out here in the middle of nowhere!"
        # <Souta>
        souta "Um, have you even SEEN the mountain of homework I have to do?"
        # <Sakura>
        sakura "Oh, homework, huh ..."
        show sakura 4 at center with effect_8 # ld c,":a;tachie\sakura4.jpg",8

        # <Sakura>
        sakura "That just won't do at all, kid!  You can't just procrastinate until the last second, and you know it."
        # <Souta>
        souta "Um, first of all, I've already done some of it, and second of all, I've still got half of summer break left."
        show sakura 1 at center with effect_8 # ld c,":a;tachie\sakura1.jpg",8

        # <Sakura>
        sakura "See, I always used to be the type who did her homework as soon as possible, so ..."
        # <Souta>
        souta "... so you were the good little student who everyone copied off of right before school began again, in other words."
        show sakura 16 at center with effect_8 # ld c,":a;tachie\sakura16.jpg",8
        # <Sakura>
        sakura "Ugh, I REALLY wish you wouldn't put it that way."
        "But the grimace on her face tells me that I'm not entirely wrong."
        "Takes one to know one, I guess.  I'm the same way, more or less, so I can't really make fun of her."
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "Oh, I have a good idea!  Why don't I help you out, huh?"

        jump tetudatteageyouka # goto *tetudatteageyouka

        return

    label niwaiku: # *niwaiku

        "Sure, why not go out and get some fresh air?"
        "I get up, stretch, and walk out of my room, and then out of the building."

        scene black with effect_4 # bg black,4

        scene bg haikei-niwa2-1 with effect_4 # bg "image\haikei-niwa2-1.jpg",4

        # <Souta>
        souta "Oh, wow ... it was so dark yesterday that I never even knew this courtyard was here."
        "Not a single soul in sight, though ..."
        "A breeze whispers through the trees and past my face.  It's a refreshing feeling."
        # <Souta>
        souta "Man ..."
        "Feels good to stretch out in the open every once in a while."
        "I mean, yeah, I've got an air-conditioned room I could be lazing away in right now, but ..."
        "... but you know, there's something to be said about being outdoors like this."
        "The green of the grass, the shade of the trees -- this is more than enough."
        "Yeah, there's something amazing about being out here in the mountains."
        "A strong wind suddenly rips through the area."
        "I can hear its voice everywhere."
        # <Souta>
        souta "Man, feels so good ..."
        "Well, this is really refreshing, but I gotta return to my cage of a room sooner rather than later and start studying again."
        "Why do they always assign us so much homework, anyhow?!"
        # <Souta>
        souta "Sure, my high school's known to be really tough, but what the hell is up with some of these workbooks?"
        "I can feel my eyes glazing over just at the thought of them."
        # <Souta>
        souta  "I mean ... come on, for Christ's sake, a HOME EC textbook?!"
        "A REALLY ABNORMAL one at that.  Why the hell is knowing the molecular structure of detergent important, for instance?  And that section on how to butcher a cow?  Dear GOD."
        "The worst part?  Our (grossly overweight) Home Ec teacher WROTE THIS BOOK HERSELF.  Talk about dedication.  And enthusiasm.  And insanity."
        # <Souta>
        souta "Goddamn it, she's, like, Godzilla meets Martha Stewart!"
        # <???>
        unknown "What's wrong with Martha Stewart, kid?"
        # <Souta>
        souta "Wha-?!"
        # TODO: earthquake
        # quake 8,500
        show sakura 6 at center with effect_8 # ld c,":a;tachie\sakura6.jpg",8
        # TODO: Find why it doesnt works as it meant to be
        play music "audio/music/tam-n09r.ogg" # bgm "sound\tam-n09r.ogg"
        # <Sakura>
        sakura "C'mon, wakey wakey now.  And no need to be so startled, you know ..."
        "Oh, and by the way, this is EXACTLY what Marthazilla does to me when I fall asleep in her class."
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "You look like you're thinking of something really EVIL, too, from the look on your face, huh?"
        # <Sakura>
        sakura "Spill, spill!  Thinking about your girlfriend, aren't you?"

        # select "`N-no way!",*tigau,"`And if I am?",*dousuru
        menu:
            "N-no way!":
                jump tigau
            "And if I am?":
                jump dousuru

        return

    label tigau: # *tigau

        # <Souta>
        souta "N-no way!"
        # <Sakura>
        sakura "Hmm, that's awfully suspicious ..."
        show sakura 13 at center with effect_8 # ld c,":a;tachie\sakura13.jpg",8

        # <Sakura>
        sakura "Well, whatever."
        # <Sakura>
        sakura "I won't press you too hard on it -- ah, to be that young again!"

        jump konnitiwa # goto *konnitiwa

        return

    label dousuru: # *dousuru

        $ var_1 += 1 # add %1,1

        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "Hehe, I knew it, you high-schooler you!"
        # <Sakura>
        sakura "But, uh, mind if I say something?"
        show sakura 1 at center with effect_8 # ld c,":a;tachie\sakura1.jpg",8

        # <Sakura>
        sakura "You don't REALLY have a girlfriend, do you now?"
        # <Souta>
        souta "... at least your intuition's in fine working order ..."
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "That's right that's right, womens' intuition is hard to beat!"
        show sakura 4 at center with effect_8 # ld c,":a;tachie\sakura4.jpg",8

        # <Sakura>
        sakura "AND WHAT DO YOU MEAN BY 'AT LEAST'?!"
        # <Souta>
        souta "Exactly what you think it means, thank you very much."
        # <Sakura>
        sakura "Eh, well, whatever."

        jump konnitiwa # goto *konnitiwa

        return

    label konnitiwa: # *konnitiwa

        show sakura 1 at center with effect_8 # ld c,":a;tachie\sakura1.jpg",8

        # <Sakura>
        sakura "Anyway, good morning, Souta!  Fancy seeing you again so soon."
        # <Souta>
        souta "Oh, hi ... uh ... ma'am?"
        show sakura 5 at center with effect_8 # ld c,":a;tachie\sakura5.jpg",8

        # <Sakura>
        sakura "Yuck!  You're making me SICK here!"
        # <Souta>
        souta "You MADE me talk like this yesterday because you're older than me, OR HAVE YOU FORGOTTEN ALREADY?!"
        show sakura 6 at center with effect_8 # ld c,":a;tachie\sakura6.jpg",8

        # <Sakura>
        sakura "Oh, yeah, that's right ..."
        # <Sakura>
        sakura "But you know what, let's just, uh, pretend that never happened.  Makes me feel really weird, see."
        # <Souta>
        souta "(... this girl is nuts ...)"
        # <Sakura>
        sakura "In any case, what're you doing out here, Souta?"
        # <Souta>
        souta "Oh, nothing much.  Just relaxing and enjoying the breeze, as you can see."
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "Shouldn't you be STUDYING, kid?  This time only comes once in your life!"
        # <Sakura>
        sakura "You'll be grown up before long, and regretting that you didn't study hard when you should have."
        # <Souta>
        souta "Whoa, where'd you come from, GRANDMA?"
        show sakura 5 at center with effect_8 # ld c,":a;tachie\sakura5.jpg",8

        # <Sakura>
        sakura "G-GRANDMA?!  How rude!"
        # <Souta>
        souta "Didn't you tell me yourself that you wanted to be seen as an adult?"
        # <Sakura>
        sakura "I WANT TO BE SEEN AS A GIRL MY AGE, THANK YOU VERY MUCH!"
        # <Souta>
        souta "Beggars can't be choosers, sorry."
        # <Souta>
        souta "Anyway, got a ton of homework to do, but that isn't anything for you to be worried about."
        show sakura 11 at center with effect_8 # ld c,":a;tachie\sakura11.jpg",8

        # <Sakura>
        sakura "Oh, I have a good idea!  Why don't I help you out, huh?"

        jump tetudatteageyouka # goto *tetudatteageyouka

        return

    label tetudatteageyouka: # *tetudatteageyouka

        # select "`... are you serious?",*honkide,"`Huh?  Sure, why not?",*iiyo,"`I'd love that, thanks.",*onegaisiyoukana
        menu:
            "... are you serious?":
                jump honkide
            "Huh?  Sure, why not?":
                jump iiyo
            "I'd love that, thanks.":
                jump onegaisiyoukana

        return

    label honkide: # *honkide

        $ var_1 += 1 # add %1,1

        # <Souta>
        souta "... are you serious?"
        show sakura 2 at center with effect_8 # ld c,":a;tachie\sakura2.jpg",8

        # <Sakura>
        sakura "Oh come ON, don't insult me like that!  AND STOP LOOKING AT ME THAT WAY!"
        # <Souta>
        souta "But I'm really worried here ..."
        # <Souta>
        souta "... I mean, you really don't look that smart to me ..."
        # <Sakura>
        sakura "Shut up!"

        jump koredemo # goto *koredemo

        return

    label iiyo: # *iiyo

        # <Souta>
        souta "Huh?  Sure, why not?"
        # <Souta>
        souta "You DO look kinda slow to me, but hey, whatever."
        show sakura 2 at center with effect_8 # ld c,":a;tachie\sakura2.jpg",8

        # <Sakura>
        sakura "HEY!"
        jump koredemo # goto *koredemo

        return

    label koredemo: # *koredemo

        # <Sakura>
        sakura "I'll have you know that up until awhile ago I was in nursing, and yes, I DO happen to know more than a high-schooler like you."
        # <Souta>
        souta "Huh, so you were a nurse, Sakura?"

        jump unmaane # goto *unmaane

        return 

    label onegaisiyoukana: # *onegaisiyoukana

        $ var_1 += 2    # add %1,2
        $ var_3 += 1    # add %3,1

        # <Souta>
        souta "I'd love that, thanks."
        # <Sakura>
        sakura "Roger!  Leave it to me!"
        "And then she strikes this incredibly determined AND PREPOSTEROUS pose."
        # <Souta>
        souta "What's your strongest subject, anyway?"
        show sakura 1 at center with effect_8 # ld c,":a;tachie\sakura1.jpg",8

        # <Sakura>
        sakura "Oh, biology and stuff like that, I suppose."
        # <Sakura>
        sakura "I used to be a nurse, see?"
        # <Souta>
        souta "No kidding, huh?"
        jump unmaane # goto *unmaane

        return

    label unmaane: # *unmaane

        show sakura 6 at center with effect_8 # ld c,":a;tachie\sakura6.jpg",8
        pause 0.5 # delay 500
        show sakura 9 at center with effect_8 # ld c,":a;tachie\sakura9.jpg",8

        # <Sakura>
        sakura "W-well, yeah, I guess ..."
        # <Souta>
        souta "Kind of weird for a nurse to be an inpatient at a place like this, isn't it?"
        # <Sakura>
        sakura "Y-yeah, it is, kinda."
        # <Sakura>
        sakura "Ahahaha ... gotta take care of your health, huh?"
        # <Souta>
        souta "Speaking of which, how'd you end up here in the first place, Sakura?"
        # <Sakura>
        sakura "Hey, kind of rude of you to ask that, isn't it?"
        # <Souta>
        souta "Oh ... sorry, didn't mean to pry ..."
        # <Sakura>
        sakura "Not that I really mind."
        # <Sakura>
        sakura "See, there were a few things going on,\nand ..."
        # <Sakura>
        sakura "... a doctor friend of mine told me about this place, so ..."
        # <Souta>
        souta "..."
        "In other words, she got hospitalized here because she WANTED TO BE HOSPITALIZED, is that the only reason?"
        # <Sakura>
        sakura "... oh, but that isn't really the reason why I was admitted, so ..."
        # <Sakura>
        sakura "..."
        show sakura 13 at center with effect_8 # ld c,":a;tachie\sakura13.jpg",8

        # <Sakura>
        sakura "... sorry, I guess I'm going to have to keep it a secret after all."
        # <Souta>
        souta "No worries -- it isn't as if I wanted to know that badly anyway."
        # <Souta>
        souta "Rude of me to ask in the first place, so there's no need for you to apologize to me."
        # <Sakura>
        sakura "Thank you then ... it's kind of a sensitive subject matter, so ..."
        # <Souta>
        souta "...?"
        # <Souta>
        souta "You know, you've been speaking awfully weirdly for the last little while, but ..."
        # <Souta>
        souta "... but oh well, whatever."
        # <Souta>
        souta "You're just weird like that, I guess."
        show sakura 5 at center with effect_8 # ld c,":a;tachie\sakura5.jpg",8

        # <Sakura>
        sakura "HEY, WHAT THE HECK?!"
        # <Sakura>
        sakura "Don't call me a weirdo!"
        # <Souta>
        souta "Heh, nothing wrong with being called one."
        # <Souta>
        souta "Besides, it's the truth, isn't it?"
        # <Sakura>
        sakura "AND HOW IS THAT THE TRUTH?!"
        # <Souta>
        souta "Um, you're this 22-year-old who looks like a 15-year-old Lolita-type character?"
        # <Souta>
        souta "Don't tell me -- you've had your photo taken for those kinds of magazines before, haven't you?"
        # <Souta>
        souta "You know, wearing some French maid outfit or something?"
        show sakura 4 at center with effect_8 # ld c,":a;tachie\sakura4.jpg",8

        # <Sakura>
        sakura "Oh, QUIT IT already with your Lolita-this Lolita-that!  You ought to be ashamed for making fun of an older woman like this!"
        # <Souta>
        souta "Haha, you can 'older woman' me all you want, but I'm afraid it's got no power, not when you're making faces like that."
        show sakura 16 at center with effect_8 # ld c,":a;tachie\sakura16.jpg",8

        # <Sakura>
        sakura "HEY!"
        show sakura 6 at center with effect_8 # ld c,":a;tachie\sakura6.jpg",8

        # <Sakura>
        sakura "Oh, it's almost examination time already?"
        show sakura 1 at center with effect_8 # ld c,":a;tachie\sakura1.jpg",8

        # <Sakura>
        sakura "Gotta run -- see you tomorrow, Souta!"
        # <Souta>
        souta "See ya later, Lolita girl!"
        show sakura 2 at center with effect_8 # ld c,":a;tachie\sakura2.jpg",8

        # <Sakura>
        sakura "DON'T YOU DARE CALL ME THAT!"
        hide sakura with effect_10 # cl c,10
        "Then she walks back into the hospital.  Complaining loudly about my lack of manners the entire time."
        # <Souta>
        souta "Man, it's fun to mess with her ..."
        "Oh, wow, it's already 4:00PM?  High time I got back to my room and started studying again, then."

        scene black with effect_4 # bg black,4


        play music tamsu03r # bgm "sound\tamsu03r.ogg"

        scene bg haikei-gaikei1 with effect_4 # bg "image\haikei-gaikei1.jpg",4

        "Well then ... what to study next ..."
        "Hmm ... there's English ..."
        "... naaah, best to do what I always do with that: save it until the very last moment and finish it in a mad dash."
        "So maybe something like Chemistry, then ..."
        # <???>
        unknown "Excuse me, sir ..."
        scene black with effect_10 # bg black,10
        pause 0.3 # delay 300
        scene bg deai-mirai with effect_10 # bg "image\deai-mirai.jpg",10
        $ persistent.gallery_209 = 1 # mov %209,1

        "I turn with surprise to face this unexpected intrusion ..."
        "... only to find a girl around my age staring back at me with a frantic expression on her face."
        # <Girl>
        girl "My apologies for bothering you, sir!"
        # <Girl>
        girl "But have you seen a cat around here?"
        # <Souta>
        souta "Um, no I haven't, but ..."
        # <Souta>
        souta "... is something the matter?"
        # <Girl>
        girl "Um ... well ..."
        # <Girl>
        girl "... this particular kitty has run off with something really important, so ..."
        # <Souta>
        souta "Huh, you're allowed to keep pets around here?  Never knew ..."
        # <Girl>
        girl "No sir, the cat doesn't belong to me."
        # <Girl>
        girl "He's a stray, to be exact, but he does seem to enjoy staying around this area."
        # <Souta>
        souta "... and they allow that?"
        # <Girl>
        girl "Hmm, well, I don't know the specifics, but ... he never does try to come inside, so I do think he's tolerated."
        # <Souta>
        souta "Huh ..."
        # <Souta>
        souta "And what's the cat's name?"
        # <Girl>
        girl "Huh?"
        # <Souta>
        souta "As I said, what's his name?"
        # <Souta>
        souta "Be easier to search for him if I knew his name, you know."
        # <Girl>
        girl "Huh?"
        # <Souta>
        souta "Oh for crying out loud!  I'm saying I'll help you look for him, all right?  Faster that way, and all!"
        # <Girl>
        girl "Huh?  HUH?!"
        # <Girl>
        girl "Y-you're willing to help me, sir?"
        # <Souta>
        souta "That's what I just said, obviously!"
        # <Girl>
        girl "Th-thank you very much, sir!"
        # <Girl>
        girl "Words cannot express how grateful I am!  Truly, I ...!"
        "She blabbers on as she bows deeply to me.  Multiple times."
        # <Souta>
        souta "Um, uh, no need to kowtow to me like that, really ..."
        # <Souta>
        souta "So, uh ... well, can you tell me about this cat?  What it looks like, for instance?"
        # <Girl>
        girl "Yessir!"

        scene black with effect_4 # bg black,4
        pause 1.0 # delay 1000
        scene bg deai-mirai with effect_10 # bg "image\deai-mirai.jpg",10
        pause 0.3 # delay 300

        "Okay, so according to her this cat's white and black, and kind of on the short chubby side ... huh."
        # <Souta>
        souta "And you don't happen to know the rough direction he ran off to, by any chance?"
        # <Girl>
        girl "No sir, I don't ... he was going awfully fast, so ..."
        # <Souta>
        souta "Well, they're pretty speedy little critters when they want to be."
        # <Girl>
        girl "Do you own a cat, sir?"
        # <Souta>
        souta "No, but a friend of mine does."
        # <Souta>
        souta "Although that one's a total housecat."
        # <Girl>
        girl "... house ... cat ...?"
        "Man ... so she's never heard of a housecat?  She must have been here since she was really young, then."
        # <Souta>
        souta "Well ... when you keep a cat inside your home, he's a housecat."
        # <Girl>
        girl "Oh!  Yes, I see, that makes sense."
        # <Girl>
        girl "I think I'd end up feeling a little sorry for a cat like that, to be completely honest, sir."
        # <Souta>
        souta "Perhaps so ..."
        # <Souta>
        souta "Oh yeah!  Are there any places where this cat of yours likes to hang out?"
        # <Girl>
        girl "Huh?"
        # <Souta>
        souta "Well, see, usually, cats have certain areas they consider their territory ..."
        # <Souta>
        souta "... and they always end up going there when they've run off with something."
        # <Souta>
        souta "So if we're going to look for him, best to start with places like that, you know?"
        # <Souta>
        souta "Or maybe you've already looked in those areas?"
        # <Girl>
        girl "That makes so much sense!"
        # <Souta>
        souta "... huh?"
        # <Girl>
        girl "Of course!  I should have known!"
        # <Souta>
        souta "Um ... no offense or anything, but ..."
        # <Souta>
        souta "... um, you've been searching for him this entire time without even a hint of a battle plan?"
        # <Girl>
        girl "Huh ...?  Oh, um ... ahahaha ..."
        # <Girl>
        girl "I was so worried, so ... you see ... I couldn't focus, and ..."
        # <Souta>
        souta "O-oh, of course ..."
        "Um, is this girl retarded or something ...?"
        # <Girl>
        girl "Well, there are three places I can think of off the top of my head, sir."
        # <Girl>
        scene black with effect_4 # bg black,4
        pause 0.3 # delay 300
        scene bg haikei-niwa4 with effect_4 # bg "image\haikei-niwa4.jpg",4
        girl "1. the courtyard in front of the hospital buildings ..."
        # <Girl>
        scene black with effect_4 # bg black,4
        pause 0.3 # delay 300
        scene bg haikei-niwa5-1 with effect_4 # bg "image\haikei-niwa5-1.jpg",4
        "2. the passageway between the hospital buildings and the clinic ..."
        # <Girl>
        scene black with effect_4 # bg black,4
        pause 0.3 # delay 300
        scene bg haikei-niwa2-1 with effect_4 # bg "image\haikei-niwa2-1.jpg",4
        "3. the quadrangle in front of the staff building."
        scene black with effect_10 # bg black,10

        "I know this sanatorium campus has five buildings total; Grandpa had told me as much before."
        "Two hospital buildings, where all the inpatients live."
        "One five-story staff building: the first three floors are offices, and the top two floors are staff apartments."
        "The apartment Grandpa put me up in is on the fifth floor of that building."
        "Then there's a clinic, where outpatients come for checkups and such."
        "And finally there's a rehabilitation facility."
        "Actually, that last one's weird.  This place is a sanatorium -- what need does it have for a rehab clinic?"
        "According to Grandpa, they've got all sorts of weightlifting gear there: heavy barbells, free weights, the lot."
        "Grandpa told me that I could use that equipment freely, but I'm not an Ironman like him -- just staring at those weights makes my head hurt."
        scene bg haikei-gaikei1 with effect_10 # bg "image\haikei-gaikei1.jpg",10
        pause 0.3 # delay 300
        # <Souta>
        souta "Well, then, let's try ..."

        # add %2,3
        $ var_2 += 3

        # select "`... point 1.",*point1,"`... point 2.",*point2,"`... point 3.",*point3
        menu:
            "... point 1.":
                jump point1
            "... point 2.":
                jump point2
            "... point 3.":
                jump point3

        return

    label point1: # *point1
        $ var_2 -= 1    # sub %2,1
        $ var_6 += 1    # mov %6,1
        scene black with effect_4 # bg black,4
        scene bg haikei-niwa4 with effect_4 # bg "image\haikei-niwa4.jpg",4

        "We've arrived at the courtyard."
        "But there's no sight of a cat, or anything like it."
        show mirai 7 at center with effect_8 # ld c,":a;tachie\mirai7.jpg",8
        # <Girl>
        girl "He's not here ..."
        # <Souta>
        souta "Yeah, let's go look somewhere else."

        "Let's see, we'll try ..."

        jump modori # goto *modori

        return

    label point2: # *point2
        scene black with effect_4 # bg black,4
        scene bg haikei-niwa5-1 with effect_4 # bg "image\haikei-niwa5-1.jpg",4
        "We've arrived at the pathway to the clinic."
        stop music # bgmstop
        # stop
        "At first there doesn't seem to be anything around ... but then!"
        # ;�o�b�I�I\

        play sound panic # bgm "sound\Panic.ogg"


        "There's something furry up ahead of us!"
        # <Souta>
        souta "Hey!  Is that him?"
        show mirai 5 at center with effect_8 # ld c,":a;tachie\mirai5.jpg",8

        # <Girl>
        girl "Yes sir!  That's Rin!"
        # <Souta>
        souta "C'mon, let's go after him!"
        # <Girl>
        girl "Yessir!"
        scene black with effect_4 # bg black,4
        scene bg haikei-niwa5-1 with effect_4 # bg "image\haikei-niwa5-1.jpg",4
        show mirai 5 at center with effect_10 # ld c,":a;tachie\mirai5.jpg",10

        "Rin takes one look at us running toward him, and then bolts."
        "And sure enough, it DOES look like he's holding a bag or something like that with his mouth."
        # <Souta>
        souta "Damn it, he's going to lose us at this rate!"
        # <Souta>
        souta "Let's split up!  I'll head this way, and you head that way, got it?"
        # <Girl>
        girl "A pincer attack?  Okay sir, you got it!"
        # <Souta>
        souta "That's right!"
        scene black with effect_4 # bg black,4
        scene bg haikei-niwa5-1 with effect_4 # bg "image\haikei-niwa5-1.jpg",4

        "And so we do just that."
        "But to be completely honest, I have absolutely no confidence this will work."
        "I mean, look at me -- I'm a nerdy weakling.  This is going to be all-or-nothing here."
        "And so I take off in (my best imitation of) a sprint."
        "My lungs already feel like they're about ready to burst."
        scene black with effect_4 # bg black,4
        scene bg haikei-niwa5-1 with effect_4 # bg "image\haikei-niwa5-1.jpg",4

        show mirai 5 at center with effect_10 # ld c,":a;tachie\mirai5.jpg",10
        # <Girl>
        girl "Rin!"
        "I can see the girl up ahead of me -- as well as the cat."
        "When the cat sees the girl running toward him, he immediately skids to a halt, and changes direction."

        jump imada # goto *imada

    label point3: # *point3
        $ var_2 -= 1 # sub %2,1
        $ var_7 += 1# mov %7,1
        scene black with effect_4 # bg black,4
        scene bg haikei-niwa2-1 with effect_4 # bg "image\haikei-niwa2-1.jpg",4
        "Here we are, in front of the staff building."
        "But there's nothing in sight -- no human beings, and certainly not a cat."
        show mirai 7 at center with effect_10 # ld c,":a;tachie\mirai7.jpg",10
        # <Girl>
        girl "He's not here ..."
        # <Souta>
        souta "Yeah, let's go look somewhere else."

        "Let's see, we'll try ..."
        jump modori # goto *modori

        return

    label modori: # *modori

        # if %6=1 && %7=1 goto *point2

        # if %6=1 && %7=0 select "`... point 2.",*point2,"`... point 3.",*point3

        # if %6=0 && %7=1 select "`... point 1.",*point1,"`... point 2.",*point2

        if var_6 == 1 and var_7 == 1:
            jump point2
        if var_6 == 1 and var_7 == 0:
            menu: 
                "... point 2.":
                    jump point2
                "... point 3.":
                    jump point3
        if var_6 == 0 and var_7 == 0:
            menu:
                "... point 1.":
                    jump point1
                "... point 3.":
                    jump point3
        return

    label imada: # *imada

        "Now is the time!"
        # select "`DIVINE ASSAULT!!!",*jibundetobu,"`... let's leave it to the girl.",*onnanokonimakasu
        menu:
            "DIVINE ASSAULT!!!":
                jump jibundetobu
            "... let's leave it to the girl.":
                jump onnanokonimakasu

        return

    label jibundetobu:# *jibundetobu
        $ var_2 += 2# add %2,2
        "NIBELUNG VA-"
        # ;�΂��I�I\
        scene black with effect_1 # bg black,1
        play sound koukaon_g2 # dwave 0,"sound\koukaon_g2.wav"
        "But the cat calmly sidesteps my dive, and jumps right into the girl's arms instead."
        play sound hit63 # dwave 0,"sound\hit63.wav"
        # ;�h�K�@�I�I
        # TODO: earthquake
        # quake 10,1000
        # <Souta>
        souta "URGH!!!"
        "Result: my glorious dive meets even more glorious failure, and my head meets the cold hard concrete of reality."
        scene bg haikei-niwa5-1 with effect_10 # bg "image\haikei-niwa5-1.jpg",10
        show mirai 5 at center with effect_10 # ld c,":a;tachie\mirai5.jpg",10

        # <Girl>
        girl "Um ... are you okay, sir?"
        "She's got what seems like genuine concern in her voice.  Man, I must look quite the sight right now."
        # <Souta>
        souta "Y-yeah, I'll be fine ..."
        "And when I pick my face off the ground, I realize I've got something clutched in my hands."
        "It's this nice soft and lacy scrap of cloth and ..."
        pause 0.5 # wait 500
        play sound pyoro23 # dwave 0,"sound\pyoro23.wav"
        # <Souta>
        souta "WHA-?!  P-p-p-PANTIES?!"
        # TOOD: earthquake
        # quake 6,500
        "... unfortunately for me, that's EXACTLY what I've got in my hands."

        jump kaomakka # goto *kaomakka

        return

    label onnanokonimakasu: # *onnanokonimakasu

        $ var_2 += 1 # add %2,1

        # <Souta>
        souta "He went that way!"
        # <Girl>
        girl "Yessir!"
        "But instead of trying to run away, the cat does a blindingly fast 180 ... and leaps at the girl's chest."
        # <Girl>
        girl "Eek!"
        play sound koukaon_g2 # dwave 0,"sound\koukaon_g2.wav"
        hide mirai # cl c,1
        # ;�ǂ����I�I
        # TODO: earthquake
        # quake 8,500
        "... at the impact, the girl teeters ... and then topples over backwards."
        # <Souta>
        souta "A-are you okay?"
        "I ask as I rush over to her."

        show mirai 11 at center with effect_10 # ld c,":a;tachie\mirai11.jpg",10
        # <Girl>
        girl  "Ow ow ow ... yes sir, I'm fine ..."
        "It looks like the cat dropped the thing it had in his mouth ..."
        # <Souta>
        souta  "... so is this what you were looking for?"
        "I say as I pick it up."
        "It's this nice soft and lacy scrap of cloth and ..."
        pause 0.5 # wait 500
        play sound pyoro23 # dwave 0,"sound\pyoro23.wav"
        # <Souta>
        souta "WHA-?!  P-P-P-PANTIES?!"
        # TODO: earthquake
        # quake 6,500
        "... unfortunately for me, that's EXACTLY what I've got in my hands."

        jump kaomakka # goto *kaomakka

        return

    label kaomakka: # *kaomakka

        show mirai 8 at center with effect_8 # ld c,":a;tachie\mirai8.jpg",8
        # <Girl>
        girl "Eek!!!"
        "Now the girl's blushing furiously.  Oh great."
        "And my brain's overclocking itself to UNSAFE levels just trying to figure out how I'm going to navigate this one."
        "..."
        stop music # bgmstop
        pause 0.3 # delay 300
        "... result:"
        pause 0.3 # delay 300
        # <Souta>
        souta "I'm so sorry!!!"
        "I say with a low bow, handing the panties back to her in the same motion."

        play music tamsu03r # bgm "sound\tamsu03r.ogg"
        show mirai 5 at center with effect_8 # ld c,":a;tachie\mirai5.jpg",8

        # <Girl>
        girl "Um ... sir ..."
        "She's blushing even MORE furiously now, and it looks like she's even about to cry."
        # <Souta>
        souta "... umm ... really ... I'm really really sorry about this ..."
        "And I bow as deeply as I possibly can."
        # <Girl>
        girl "Oh, no sir, please ... you have no need to apologize to me ..."
        # <Girl>
        girl "Y-y-y-you see ... it's ... all my fault for letting him steal it in the first place ..."
        # <Girl>
        girl "A-a-and it's okay!  I'd just washed it anyway, so ... so ..."
        "Man, that's kinda disappointi- ... ERR WAIT A SECOND."
        "I'M NOT A PERVERT, I SWEAR."
        "... but ... you know ..."
        # <Girl>
        girl "... is something wrong?  Sir?"
        # <Souta>
        souta "N-n-n-n-n-no!  E-e-e-e-e-everything's just f-f-f-f-fine!"
        "Well, at least one thing's cleared itself up, though.  No wonder she was in such a state when I first met her."
        # <Girl>
        girl "Uh, um ... thank you so much sir ... for helping me out ..."
        # <Souta>
        souta "No, it was lots of fun an- ... NO WHAT THE HELL AM I SAYING?!"
        # <Souta>
        souta "Um, anyway, I'm glad you got your, uh, precious thing back."
        # <Girl>
        girl  "Y-yes sir ..."
        "And now I've made her blush furiously again."
        "Damn it, that was NOT the right thing to say."
        # <Girl>
        girl "Uh ... um ... sir?"
        # <Souta>
        souta "Y-y-yeah?"
        # <Girl>
        girl "M-m-m-may I have your name, please?"
        # <Souta>
        souta "Huh ...?"
        # <Girl>
        girl "Well ... uh ... um ..."
        # <Girl>
        girl "I-i-i-if it isn't too much to ask, sir ... I'd, um, like to know your name ..."
        # <Souta>
        souta "Oh, uh ..."
        # <Souta>
        souta "I'm Souta Kugayama."
        # <Girl>
        girl "Souta ... Kugayama?"
        # <Souta>
        souta "Yeah, and you are?"
        # <Girl>
        girl "My name is Mirai, sir."
        # <Souta>
        souta "Mirai, eh?"
        # <Souta>
        souta "I'll only be around here for a short while, but it's nice to meet you."
        show mirai 4 at center with effect_8 # ld c,":a;tachie\mirai4.jpg",8

        # <Mirai>
        mirai "Nice to meet you too, sir!"
        show mirai 9 at center with effect_8 # ld c,":a;tachie\mirai9.jpg",8

        # <Mirai>
        mirai "Speaking of which, what brings you to this place, sir?"
        # <Souta>
        souta "Oh, I'm not a patient, if that's what you're asking."
        # <Mirai>
        mirai "Huh?  Then why ...?"
        # <Souta>
        souta "Oh, my Grandpa runs this place, see ..."
        # <Souta>
        souta "... and I'm just here visiting, that's all."
        show mirai 2 at center with effect_8 # ld c,":a;tachie\mirai2.jpg",8

        # <Mirai>
        mirai "Oh, wow, the Director's grandson.  So I really AM right in calling you 'sir', then."
        # <Souta>
        souta "Heh, hardly.  And you don't have to call me that, you know."
        show mirai 1 at center with effect_8 # ld c,":a;tachie\mirai1.jpg",8

        # <Mirai>
        mirai "And how long will you be with us, sir?"
        # <Souta>
        souta "Oh, about two weeks, maybe ...?"
        # <Mirai>
        mirai "Then perhaps we'll see each other again?"
        # <Souta>
        souta "I think I'd like that.  How about you?"
        show mirai 3 at center with effect_8 # ld c,":a;tachie\mirai3.jpg",8

        # <Mirai>
        mirai "Oh, I'm so happy ... I don't really have anyone to talk to, so ..."
        # <Souta>
        souta "Yeah, I just got here, so I'm in the same boat as you."
        # <Souta>
        souta "Speaking of which, Mirai, how'd you end up here?"
        show mirai 8 at center with effect_8 # ld c,":a;tachie\mirai8.jpg",8

        # <Mirai>
        mirai "M-m-m-me?  Well ..."
        show mirai 7 at center with effect_8 # ld c,":a;tachie\mirai7.jpg",8

        # <Mirai>
        mirai "... um ... well, I, uh ..."
        show mirai 6 at center with effect_8 # ld c,":a;tachie\mirai6.jpg",8

        # <Mirai>
        mirai "... I don't ... really remember ..."
        # <Souta>
        souta "... you don't remember ..."
        "... I'm SUCH an idiot ..."
        "I mean, do I EVER learn?  I did the same thing to Sakura only a little while ago, for crying out loud!"
        # <Souta>
        souta "Sorry ..."
        show mirai 5 at center with effect_8 # ld c,":a;tachie\mirai5.jpg",8

        # <Mirai>
        mirai "Oh, n-n-no, it's okay ..."
        # <Souta>
        souta "W-w-w-well, I hope your memory comes back soon!"
        show mirai 8 at center with effect_8 # ld c,":a;tachie\mirai8.jpg",8

        # <Mirai>
        mirai "...!"
        show mirai 2 at center with effect_8 # ld c,":a;tachie\mirai2.jpg",8
        # <Mirai>
        mirai "Y-y-yes sir!  I'll try my hardest!"
        # <Souta>
        souta "Well then, let's get out of here."
        # <Souta>
        souta "After all, we've caught the cat, and got what we came here for."


        # <Mirai>
        mirai "Yes sir, you're right ..."
        "She says as she gently puts Rin back down on the ground."
        # <Rin>
        rin "Meow!"
        # <Mirai>
        mirai "See you tomorrow, Rin, okay?"
        # <Mirai>
        mirai "And goodbye now, sir!"

        hide mirai with effect_10 # cl c,10
        "And with a few waves of the hand, she walks back toward -- and then into -- the hospital."
        # <Souta>
        souta "Oh, man, what a day ..."
        "God, I've been putting my foot in my mouth all day now."
        "I gotta remember that no matter how healthy people around here seem, everyone's got secrets that shouldn't be plumbed ..."
        "... then again, that's kind of hard to do when you've got people as shameless as Sakura around, I guess ..."
        # <Rin>
        rin "Meow!"
        "Speaking of shameless, now this here cat is nuzzling me for all he's worth."
        "Yeah, this one's a total mercenary.  I can tell that already."
        "One look down his tail, and one other thing becomes manifestly evident, too."
        # <Souta>
        souta "Not that I ever doubted it, but you really ARE a boy, eh?"
        # <Rin>
        rin "Meow!"
        # <Souta>
        souta "I take it you had lots of fun groping her boobs, then, huh?"
        # <Rin>
        rin "Meow meow meow meow meow!"
        # <Souta>
        souta "I thought as much ..."
        "Then I'm struck with the craziest conviction: this little guy stole Mirai's panties on purpose.  It HAS to be."
        "I give Rin a pat on the head -- mad props, cat, mad props -- and then I leave the place."

        scene black with effect_4 # bg black,4
        stop music # bgmstop
        pause 0.8 # delay 800
        play sound door04 # dwave 0,"sound\door04.wav"
        scene bg haikei-heya4 with effect_4 # bg "image\haikei-heya4.jpg",4

        play music bgm_151# bgm "sound\bgm_151.ogg"

        "Dinner's over, and I've headed back up to my room."
        # <Souta>
        souta "Damn it, I didn't get ANY studying done today ..."
        # <Souta>
        souta "And it's ALL freaking Sakura's fault."
        # <Souta>
        souta "I mean, how much time did I waste talking to her, anyway?!"
        "And then there was that girl ..."
        "Um, right, her name was ... Mirai, right ..."
        "She's really rather cute, actually."
        "And besides ..."
        "... I can't stop thinking about those white, lacy, soft ... ahahahaha ..."
        "Sakura's not bad looking at all, either ... man oh man, this situation's got some real POTENTIAL, if you know what I mean."
        # <Souta>
        souta "Ehehehehehehehe ..."
        "A crooked burst of laughter escapes from my lips."
        "..."
        "GODDAMN IT, NO I'M NOT A PERVERT THANK YOU VERY MUCH!"
        # <Souta>
        souta "Now then ..."

        # select "`... might as well got to sleep.",*mouneru,"`... let's study just a little.",*sukosineru,"`... a man's gotta do what a man's gotta do.",*tairyokusyoubu
        menu:
            "... might as well got to sleep.":
                jump mouneru
            "... let's study just a little.":
                jump sukosineru
            "... a man's gotta do what a man's gotta do.":
                jump tairyokusyoubu

        return

    label mouneru: # *mouneru

        $ var_1 += 3 # add %1,3
        $ var_3 += 1 # add %3,1

        "Eh, well, no point in overdoing things, you know?"
        "I'm tired as hell right now, I've only been here for two days, and besides, I've still got a whole two weeks to finish all this stuff off."
        "..."
        "... God I'm such a loser ..."
        "... that's about all I can think as I sink into a heavy, dreamless sleep."

        scene black with effect_10 # bg black,10
        pause 1.0 # delay 1000

        stop music # bgmstop

        scene bg higanbana4 with effect_10 # bg "image\higanbana4.jpg",10

        show day 3rd at right with effect_6 # lsp 0,":c;day\3rd.jpg",250,370
                                            # print 6

        pause 2.0                           # delay 2000
                                            # csp-1

        scene white with effect_2 # bg white,2
        # TODO: loop?
        play sound minmin # dwaveloop 0,"sound\minmin.wav"
        pause 1.0 # delay 1000

        "Oh ... man it's bright ..."
        "..."
        "HOT!"

        # TODO: Find why it doesnt works as it meant to be
        play music "audio/music/tam-n09r.ogg" # bgm "sound\tam-n09r.ogg"

        scene bg haikei-heya5 with effect_1 # bg "image\haikei-heya5.jpg",1
        pause 0.3 # wait 300
        # TODO: earthquake
        # quake 5,300
        "I jump out of bed with a start."
        # <Souta>
        souta "God, this sucks ..."
        # <Souta>
        souta "It's so warm in here ..."
        "I'm covered in sweat from head to toe, and I feel DISGUSTING."
        # <Souta>
        souta "Man, gotta go take a shower before I eat breakfast, then ..."
        "Just then, I notice what time it is."
        "1:45PM."
        "Oh, right, afternoon.  No wonder it's so freaking ho- ..."
        "... WAIT A SECOND."
        # <Souta>
        souta "AAAAAAAAAAAAAARGH!!!"
        # <Souta>
        souta "Goddamn it!  I TOTALLY OVERSLEPT!"
        # <Souta>
        souta "Ugh, now what the hell am I supposed to do?!"
        "... well ..."
        "Um, well, I guess I've got no choice now."
        "And so I frantically start doing my homework.  No meal for me today."

        stop sound # dwavestop 0
        # TODO: ?
        stop music # ?
        jump otukaremitaidane # goto *otukaremitaidane

        return

    label sukosineru: # *sukosineru

        "And so I open up my workbooks and get to work."

        scene black with effect_4 # bg black,4

        scene bg haikei-heya4 with effect_4 # bg "image\haikei-heya4.jpg",4

        # <Souta>
        souta "Okay, I think that just about does it."
        "I close the book I was working on, and then put it on top of my mountain of homework at last."
        # <Souta>
        souta "Hmph ..."
        "I lean back in my chair and stretch out for a second."
        # <Souta>
        souta "All right, time to go to sleep ..."

        scene black with effect_10 # bg black,10

        "I walk over to my bed and flop down."
        "And the moment my face touches the pillow, I feel myself falling into a deep, dreamless sleep ..."

        pause 0.8 # delay 800
        stop music # bgmstop

        scene bg higanbana4 with effect_10 # bg "image\higanbana4.jpg",10

        show day 3rd at right with effect_6 # lsp 0,":c;day\3rd.jpg",250,370

                                            # print 6

        pause 2.0 # delay 2000

                                            # csp-1

        scene white with effect_2 # bg white,2
        # TODO: Find why it doesnt works as it meant to be
        play music "audio/music/tam-n09r.ogg" # bgm "sound\tam-n09r.ogg"
        scene bg haikei-heya5 with effect_10 # bg "image\haikei-heya5.jpg",10

        "I can feel gentle rays of sunlight seeping through my eyelids.  Time to wake up ..."
        # <Souta>
        souta "Hmm ... aaaah ..."
        "Funny, I don't feel tired or heavy at all right now.  Maybe because I'm not used to this place yet."
        "Anyway, this is perfect."
        "And so I get out of bed and start my day ..."

        scene black with effect_4 # bg black,4

        scene bg haikei-heya5 with effect_4 # bg "image\haikei-heya5.jpg",4

        "After eating breakfast, I come back to my room, and sit at the desk."
        # <Souta>
        souta "I only got a little studying done yesterday, so today I'm really going to have to focus."
        "I open a workbook with renewed resolve, and get right to work."

        scene black with effect_4 # bg black,4

        pause 0.5 # delay 500
        scene bg haikei-heya5 with effect_4 # bg "image\haikei-heya5.jpg",4
        pause 0.5 # delay 500

        "... suddenly, my stomach makes an unhappy, empty sound."

        # <Souta>
        souta "Ugh ... I'm hungry ... man ..."

        pause 1.0 # delay 1000
        scene bg haikei-sora2-4 with effect_10 # bg "image\haikei-sora2-4.jpg",10
        pause 0.5 # delay 500

        "I look out the window.  I can see the sun illuminating the southern sky, nestled high among the clouds."
        # <Souta>
        souta "Oh, no wonder ... it's already lunchtime?  Man, I've been studying for a long time."

        scene bg haikei-heya5 with effect_10 # bg "image\haikei-heya5.jpg",10

        "All right, time to get myself a bite to eat, then."

        scene black with effect_4 # bg black,4

        scene bg haikei-syokudou1 with effect_4 # bg "image\haikei-syokudou1.jpg",4

        # <Souta>
        souta "Let's see ... what am I going to have for lunch today ...?"
        # select "`... cup ramen?",*ramen,"`... instant stirfry?",*tyuuka
        menu:
            "... cup ramen?":
                jump ramen
            "... instant stirfry?":
                jump tyuuka
        return

    label tairyokusyoubu: # *tairyokusyoubu

        $ var_2 += 3 # add %2,3

        # `<Souta>
        souta "... all right, a man's gotta do what a man's gotta do.  Onwards!"
        "And with as much resolve as I can muster, I plunge headlong into the thickest workbook I've got."

        scene black with effect_2 # bg black,2
        pause 0.5 # delay 500
        scene bg haikei-heya4 with effect_4 # bg "image\haikei-heya4.jpg",4
        pause 0.3 # delay 300

        # `<Souta>
        souta "All right ... not bad progress here ..."
        "I've just gone through two subjects' worth of material -- yeah, not bad at all."
        # `<Souta>
        souta "Really helps that it's so quiet around here, too -- I can really concentrate."
        # `<Souta>
        souta "Maybe I ought to come here to study every year for summer break ..."
        "And then I look up at the clock.  3:00AM?!"
        # `<Souta>
        souta "Oh, wow -- yeah, about time to wrap things up for the night."
        "As I jump into bed, I can hear the bedsprings squeaking."
        "But I'm so tired that the moment my face touches the pillow, I feel myself falling into a deep, dreamless sleep ..."

        scene black with effect_10 # bg black,10
        pause 1.0 # delay 1000
        stop music # bgmstop

        scene bg higanbana4 with effect_10 # bg "image\higanbana4.jpg",10

        show day 3rd at right with effect_6 # lsp 0,":c;day\3rd.jpg",250,370

                                            # print 6

        pause 2.0                           # delay 2000

                                            # csp-1

        scene white with effect_2 # bg white,2

        play music bgm_151 # bgm "sound\bgm_151.ogg"

        scene bg haikei-heya5 with effect_4 # bg "image\haikei-heya5.jpg",4

        # `<Souta>
        souta "Mmm ... urgh ..."
        "It's so bright by now that it's hard to stay asleep."
        "And when I crack my eyes open, the clock tells me that it's already past 10:00AM."
        # `<Souta>
        souta "Man, I kinda overslept there ..."
        "Eh, well, can't say I feel too bad.  Got a lot done last night, after all."
        "But I've still got more to do!"

        scene black with effect_4 # bg black,4
        pause 0.5 # delay 500
        scene bg haikei-heya5 with effect_4  # bg "image\haikei-heya5.jpg",4
        pause 0.3 # delay 300

        # `<Souta>
        souta "Man ..."
        # `<Souta>
        souta "Well, time for a break!"
        "It's been a few hours, the sun's high in the sky, and it's getting kind of stuffy in here."
        # `<Souta>
        souta "Might as well take a walk in the courtyard or something ..."
        jump akugayamasan # goto *akugayamasan

        return

    return