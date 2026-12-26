define var_4 = 0 # did Shota done homehowk on day1?
define var_5 = 0

label day1:
    scene black with effect_10                  # bg black,10
    pause 2.5                                   # wait 2500
    scene bg higanbana4 with effect_10          # bg "image\higanbana4.jpg",10

    show day 1st at right with effect_6     # lsp 0,":c;day\1st.jpg",250,370
                                                # print 6

    pause 2.0                                   # delay 2000
                                                # csp-1

    scene white with effect_2                   # bg white,2



    scene bg haikei-michi2 with effect_4        # bg"image\haikei-michi2.jpg",4
    pause 1.5                                   # delay 1500

    $ sakura_points = 0                         # mov %1,0
    $ mirai_points = 0                          # mov %2,0
    $ sakura_b_points = 0                       # mov %3,0

    play music bgm_151                          # bgm "sound\bgm_151.ogg"
    play sound higurasi loop                    # dwaveloop 0,"sound\higurasi.wav"

    "A cool breeze whispers past my cheeks."
    "All around me, there's nothing but the buzzing of cicadas.  The sound's tremendous."
    "It's not quite autumn yet; they have no business being out in such force."
    "But I guess that's the countryside for you."

    souta "Man, what am I doing here ...?"
    "My name's Souta Kugayama, I'm on summer break, and I've decided to spend two weeks at my grandpa's place out here in the ... middle of nowhere."
    "Well, rather, I didn't have much of a choice: my parents are off jet-setting around the world, and the housekeeper's likewise on summer break."
    "No point in staying at home."
    "So I figured I might as well go someplace nice and quiet and relaxing -- like the countryside -- and that's how I ended up here."

    souta "There it is -- oh, wow."
    "My grandpa's workplace is coming into view: this idiotically huge sanatorium and rehabilitation center nestled in the mountains."

    souta "Where's a damn bus when you need one," 
    "huh ..."
    "By the way, I've already been walking for over an hour."
    "Oh, there are commuter buses that run from the station to the rehab center, all right -- but only two per day."
    "The vast majority of patients get dropped off and picked up by car, after all.  No need for frequent mass transit service."
    "That doesn't make me feel any better; and tell me, how would YOU feel if you arrived at the station only to see the last bus of the day pull away?"
    "It's hot, it's miserable, and I'm just about ready to die of exhaustion by now."

    souta "I'M!  FREAKING!  TIRED!"
    "... and seeing as how the oxygen-starved muscles of my legs are screaming about as loud as *I* just did?"
    "Only one logical thing to do: collapse backward.  In an unceremonious heap.  On the ground."

    scene bg haikei-sora2-2 with effect_10      # bg "image\haikei-sora2-2.jpg",10

    "It's beautiful."
    "The sky's canvas is ablaze with crimsons and indigos and, in between, still other colors not yet catalogued or even imagined by man."
    "The first star of the night twinkles high above me; my hair is caressed by the chorus of the cicadas and the coolness of the breeze ..."

    # select "`... might as well rest a bit.",*sukosiyasumu,"`... might as well be on my way.",*sorosoroiku
    window show
    menu:
        "... might as well rest a bit.":
            jump sukosiyasumu
        "... might as well be on my way.":
            jump sorosoroiku
    window hide

    label sukosiyasumu:                         # *sukosiyasumu

        $ sakura_points += 1                    # add %1,1
        $ sakura_b_points += 1                  # add %3,1
        scene bg haikei-michi2 with effect_4    # bg "image\haikei-michi2.jpg",4

        souta "Still can't get over the fact that you can hear cicadas everywhere.  Aren't they more an autumn thing?"
        souta "Though I guess out here in the boonies things are different, huh?"
        "I can hear the breeze whispering through the trees.  It's lovely."
        souta "I'm feeling much cooler already ..."
        souta "Wait, wha- ...?!"
        souta "... what's SHE doing all the way out\nhere ...?"
        "Sure enough, there's this girl in a hospital gown within a stone's throw of me.  Weird, to say the least ..."
        unknown "...!"
        "... and great, she's just noticed me.  Might as well stand to meet her."
        "There's this nimble lilt to her step as she heads toward me."
        "Seems pretty young to me."
        "Yeah, just from looking at her, I can tell she must be about 15, 16 tops."
        show sakura 1 at center with effect_10  # ld c,":a;tachie\sakura1.jpg",10

        
        unknown "Hey, are you okay?  And are you lost?"
        
        unknown "Just FYI, that building up ahead's a hospital -- and there's nothing else for miles around."
        
        souta "Yeah, I know already, that's where I'm headed."
        
        souta "And what about you?  I mean, you've ... got that inpatient costume on, so ... you know?"
        
        unknown "Well, I got permission, kinda, so it's all good ..."
        show sakura 5 at center with effect_8   # ld c,":a;tachie\sakura5.jpg",8

        unknown "... and look here, it's NOT a costume!  I AM an inpatient, silly!"
        unknown "You're either awfully rude or awfully stupid, aren't you?"
        souta "I see ..."
        souta "... I mean, you don't seem to be sick at all, so I assumed you were a cosplayer or something ..."
        show sakura 11 at center with effect_8  # ld c,":a;tachie\sakura11.jpg",8

        unknown "Yeah, I know what you mean, a sweet innocent girl struck by some fatal illness, right?"
        unknown "So frail and vulnerable AND CERTIFIABLY GLOMPAB- ..."
        show sakura 2 at center with effect_8   # ld c,":a;tachie\sakura2.jpg",8

        unknown "... LOOK, I'M OBVIOUSLY NOT A COSPLAYER, OKAY?!"
        "Um, what the hell?"
        "I mean, do you USUALLY get into conversations like this with someone you've just met?"
        "Maybe she's that one-in-a-million who you get along with as if you've known each other for years, even if you're total strangers?  Or something?"
        show sakura 6 at center with effect_8   # ld c,":a;tachie\sakura6.jpg",8

        unknown "Anyway, what are you doing here?"
        unknown "I mean, visiting hours were over a long time ago, just so you know."
        souta "Oh, well, you see ..."

        scene black with effect_10              # bg black,10
        pause 0.8                               # delay 800

        "... and then I proceed to explain to her how I ended up here."
        scene bg haikei-michi2 with effect_10   # bg"image\haikei-michi2.jpg",10

        show sakura 1 at center with effect_10  # ld c,":a;tachie\sakura1.jpg",10

        unknown "Oh, so you're the Doctor's grandson, huh?"
        unknown "And you came all the way from Tokyo, huh?  Wow, must have been quite a trip."
        unknown "But, uh, why didn't you choose to take the bus, now?"
        souta "Oh shut up!  I didn't CHOOSE to miss it, thank you very much."
        show sakura 11 at center with effect_8  # ld c,":a;tachie\sakura11.jpg",8

        unknown "Ahahaha, that's really too bad!  Sorry to hear it!"
        souta "... except from the way you're laughing, I don't think you're sorry."
        show sakura 12 at center with effect_8  # ld c,":a;tachie\sakura12.jpg",8

        unknown "Oh come on!  I'm telling the truth here, and I felt really sorry for you, and ..."
        unknown "... and ..."
        unknown "... and, uh, I didn't really mean to laugh, but, uh ..."
        souta "Yeah, you're not sorry.  AT ALL."
        show sakura 1 at center with effect_8   # ld c,":a;tachie\sakura1.jpg",8

        unknown "Anyway, how long are you going to be here?"
        souta "Oh, about two weeks ..."
        unknown "Two weeks ... well, okay, maybe we'll see each other again, hmm?"
        unknown "I'm Sakura Ayase."
        show sakura 13 at center with effect_8  # ld c,":a;tachie\sakura13.jpg",8

        sakura "Nice to meet you!"
        souta "My name's Souta Kugayama."
        souta "See you around, kid."
        show sakura 4 at center with effect_8   # ld c,":a;tachie\sakura4.jpg",8

        sakura "Hold it right there!  First of all, I'm no 'kid', and second of all, I happen to be older than you anyhow."
        souta "... huh?"
        sakura "You're a high schooler, aren't you?"
        sakura "I'll have you know that I'm 22 years old, thank you very much."
        souta "WHAT?!  That's impossible!"
        souta "You totally don't look that way at all!"
        souta  "I thought you were much younger, or my age tops."
        show sakura 2 at center with effect_8   # ld c,":a;tachie\sakura2.jpg",8

        sakura "ARE YOU BLIND?!"
        souta "Oh, c'mon, shouldn't you be happy to know you look young?"
        sakura "NO.  FREAKING.  WAY."
        sakura "I mean, sure, I can get childrens' fare on trains, but AM I SUPPOSED TO BE HAPPY ABOUT THAT?"
        show sakura 5 at center with effect_8   # ld c,":a;tachie\sakura5.jpg",8

        sakura "For crying out loud ... why can't anyone accept that I'm a grownup, huh?"
        souta "... you know, you're REALLY asking the wrong guy here ..."
        sakura "Anyway, I'm older than you, so don't you go around calling me 'kid', got it?"
        souta "Got it ..."
        show sakura 1 at center with effect_8   # ld c,":a;tachie\sakura1.jpg",8

        sakura "I've got to be getting back, so I'll see you around ... kid."
        souta "Sure, thanks a bunch ... ma'am."
        sakura "You're welcome!"
        hide sakura with effect_10              # cl c,10

        souta "Man, she's WEIRD."
        souta "Anyway, my bags aren't getting any lighter, so might as well get a move on ..."
        "And in any case, I'm almost there anyhow."
        "Seems like I walked a long way while I was talking to that weirdo."

        stop sound                              # dwavestop 0
        stop music                              # bgmstop
        scene black with effect_10              # bg black,10


        jump evn0                               # goto *evn0

        return

    label sorosoroiku:                          # *sorosoroiku

        stop sound                              # dwavestop 0
        scene black with effect_4               # bg black,4
        pause 2.0                               # delay 2000

        scene bg haikei-kaidan with effect_4    # bg"image\haikei-kaidan.jpg",4

        souta "Damn it!"
        souta "He did say that it's faster to take the side roads, but, uh ..."
        souta "... where the hell ARE these side roads, anyway?!"
        souta "Damn it, Grandpa, what the hell, man!"
        unknown "Hey, you over there ... is something the matter?"
        souta "?!"
        "Totally wasn't expecting that.  And the voice came from BEHIND me, too.  Talk about a surprise."


        show sakura 1 at center with effect_10  # ld c,":a;tachie\sakura1.jpg",10

        "So I've got company.  I turn around -- and the only person in sight is a girl with shoulder-length hair."
        "Seems pretty young to me."
        "Yeah, just from looking at her, I can tell she must be about 15, 16 tops."
        unknown "Hmm, well, you don't look like one of the patients, so, uh ..."
        unknown "... what are you doing here?  Visiting someone?"
        souta "Um, well ..."

        scene black with effect_10              # bg black,10

        "... and then I proceed to tell her the whole story: how I came here, how I missed the bus, how I got horribly lost."

        scene bg haikei-kaidan with effect_10   # bg "image\haikei-kaidan.jpg",10

        show sakura 1 at center with effect_10  # ld c,":a;tachie\sakura1.jpg",10

        unknown "Oh, so you're the Doctor's grandson, huh?"
        unknown "Well, I'm not surprised ..."
        unknown "... after all, the roads are all really confusing around here."
        unknown "The side passage you're looking for is that one over there."
        souta "Oh, thanks a lot!"
        unknown "Anyway, how long are you going to be here?"
        souta "Oh, about two weeks ..."
        unknown "Two weeks ... well, okay, maybe we'll see each other again, hmm?"
        unknown "I'm Sakura Ayase."
        show sakura 11 at center with effect_8  # ld c,":a;tachie\sakura11.jpg",8

        sakura "Nice to meet you!"
        souta "My name's Souta Kugayama."
        souta "See you around, kid."
        show sakura 4 at center with effect_8   # ld c,":a;tachie\sakura4.jpg",8

        sakura "Hold it right there!"
        sakura "First of all, I'm no 'kid', and second of all, I happen to be older than you anyhow!"
        souta "... huh?"
        sakura "I'll have you know that I'm 22 years old, thank you very much."
        souta "WHAT?!  That's impossible!"
        souta "You totally don't look that way at all!"
        souta "I thought you were much younger, or my age tops."
        show sakura 5 at center with effect_8   # ld c,":a;tachie\sakura5.jpg",8

        sakura "THAT'S SO MEAN!"
        sakura "For crying out loud -- you're a high schooler, right?"
        sakura "Do I really look like a kid to you?  ARE YOU BLIND?!"
        souta "Oh, c'mon, shouldn't you be happy to know you look young?"
        sakura "NO.  FREAKING.  WAY."
        sakura "I mean, sure, I can get childrens' fare on trains, but AM I SUPPOSED TO BE HAPPY ABOUT THAT?"
        sakura "For crying out loud ... why can't anyone accept that I'm a grownup, huh?"
        souta "... you know, you're REALLY asking the wrong guy here ..."
        sakura "Anyway, I'm older than you, so don't you go around calling me 'kid', got it?"
        souta "Got it ..."
        show sakura 1 at center with effect_8   # ld c,":a;tachie\sakura1.jpg",8

        sakura "I've got to be getting back, so I'll see you around ... kid."
        souta "Sure, thanks a bunch ... ma'am."
        sakura "You're welcome!"

        hide sakura with effect_10              # cl c,10

        pause 2.0                               # delay 2000
        stop music                              # bgmstop

        souta "Man, hard to believe that she's an inpatient -- I mean, she doesn't seem sick at all."
        souta "Anyway, my bags aren't getting any lighter, so might as well get a move on ..."

        jump evn0                               # goto *evn0

        return

    label evn0:                                 # *evn0

        scene black with effect_4               # bg black,4
        play music tamsu03r                     # bgm "sound\tamsu03r.ogg"
        pause 1.5                               # wait 1500

        scene bg haikei-syokudou1 with effect_4 # bg "image\haikei-syokudou1.jpg",4


        souta "Hey Grandpa, it's been a while."
        show gen 1 at center with effect_10     # ld c,":a;tachie\gen1.jpg",10

        gen "Ah, Souta.  Welcome.  Looks ye've been well indeed."
        souta "You don't look too bad yourself, Grandpa."
        gen "Aye, laddie.  Won't be losing to a youngfella like ye quite yet, I dinnae think."
        "Yeah, so my grandpa runs this place.  That isn't the really remarkable thing about him, though."
        "This man happens to be 73 years old.  He also happens to do 250 pushups, 300 situps, and 3 kilometers through forested terrain.  EVERY.  FREAKING.  DAY."
        "I mean, that's insane!"
        gen "Ye look right tired, m'boy."
        gen "Now, I've put ye up on the top floor, farthest apartment in.  Go up, get settled.  I'll have supper ready soon enough."
        souta "Yessir."

        scene black with effect_4               # bg black,4

        "And so I go and do just that."
        "... wait a second.  Not only does he freaking run a marathon every day, he also COOKS like a gourmet chef?!"
        "Um, I'm not sure whether I'm impressed or REALLY SCARED.  Probably both ..."

        scene bg haikei-heya4 with effect_4     # bg "image\haikei-heya4.jpg",4

        pause 2.0                               # delay 2000

        "Anyway, after the meal is over, I head back to my room, finish unpacking, and then stretch out in bed."
        # <Souta>
        souta "Man, I'm exhausted ... what a day ..."
        "I take a good long look around my room."
        "Wait a second ... real thick blanket over there.  Oh God no."
        "That has to mean that it gets really chilly around these parts.  Problem: I HATE the cold."
        "Oh well, whatever.  Might as well just go to sleep for now ..."

        scene bg haikei-heya2 with effect_10    # bg "image\haikei-heya2.jpg",10

        scene black with effect_4               # bg black,4

        stop music                              # bgmstop

        pause 3.0                               # delay 3000

        "..."
        souta "... except I can't sleep ..."
        souta "Tired as hell, but I can't sleep.  WONDERFUL."
        "I glance over at the clock; it's a little past 10:30PM."
        souta "Whoa.  It's that early?  No wonder ..."
        souta "Well, not much I can do about it.  Might as well do something until I get sleepy ..."

        # select "`... like study.",*benkyou,"`... like kill some time outside.",*sotoburabura
        window show
        menu:
            "... like study.":
                jump benkyou
            "... like kill some time outside.":
                jump sotoburabura
        window hide

        return

    label benkyou:                              # *benkyou

        $ mirai_points += 2                     # add %2,2
        play music tamsi05r                     # bgm "sound\tamsi05r.ogg"

        scene bg haikei-heya4 with effect_4     # bg "image\haikei-heya4.jpg",4

        "And so I open up my Literature notebook."
        "Not a difficult subject or anything ..."
        "... at least not for me."
        "Actually, it's one of my best subjects, and back in Tokyo I let my friends copy my notes for 100 yen a pop."

        pause 0.3                               # delay 300
        scene bg haikei-sora1-4 with effect_10  # bg "image\haikei-sora1-4.jpg",10
        pause 0.3                               # delay 300

        "After a few minutes, I open up the window and take a look outside."
        "The moon's radiant in the night sky, and the pleasant chirps of the insects are everywhere."
        "A breeze sweeps into the room.  Yeah, it's kind of chilly all right.\
        # It's all so different."
        "I feel a little excited ... and a little lonely ... watching scenes and landscapes that I never knew existed up until now."
        "Out here the moon isn't always rubbed out of the sky by clouds and smog.  Out here the bright lights and loud hubbub of the city simply do not exist."
        "Of course I've always known all of this, intellectually.  But up until yesterday, I don't think I really understood what that means."

        $ var_4 = 1 # mov %4,1

        $ var_5 = 1 # mov %5,1

        scene black with effect_10              # bg black,10
        pause 2.0                               # delay 2000
        stop music                              # bgmstop
        jump evn1                               # goto *evn1

        return

    label sotoburabura:                         # *sotoburabura

        $ sakura_points += 2                    # add %1,2
        $ sakura_b_points += 1                  # add %3,1
        play music tamsi05r                     # bgm "sound\tamsi05r.ogg"

        pause 0.5                               # delay 500
        scene bg haikei-niwa2-2 with effect_4   # bg "image\haikei-niwa2-2.jpg",4
        pause 0.5                               # delay 500

        souta "Man, it's so dark I can't see a thing!"
        "Funny how you never understand just how light-polluted the cities really are until you come face-to-face with nighttime in the countryside."
        
        souta "I'm not going to be able to go anywhere until my eyes adjust ..."
        
        souta "... wait a second, I DON'T HAVE ANYWHERE TO GO ANYWAY."
        "And so I flop down on the grass and turn my face to the night sky."
        "The moon's radiant up there, and the pleasant chirps of the insects are everywhere."
        "A breeze sweeps through the area.  Yeah, it's kind of chilly all right."
        "I feel a little excited ... and a little lonely ... watching scenes and landscapes that I never knew existed up until now."
        "In the solemn still of the dark and the awesome silence of the trees I can feel just how bright the lights and just how loud the hubbub of the city really are."
        "Of course I've always known all of this, intellectually.  But up until yesterday, I don't think I really understood what that means."

        scene black with effect_10              # bg black,10
        pause 0.5                               # delay 500
        stop music                              # bgmstop
        pause 0.8                               # delay 800
        jump evn1                               # goto *evn1

        return

    return