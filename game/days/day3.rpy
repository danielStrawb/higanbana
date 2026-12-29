label day3:
    label ramen:

        $ sakura_points += 2

        # <Souta>
        souta "Sure, ramen, why not?"
        "I pick up a cup ramen from what looks like a veritable mountain of the stuff, open it up, pour some boiling water in it, and head back to my room."
        jump otukaremitaidane

        return

    label tyuuka:
        "I get out a package of instant stirfry, prepare it, and get ready to chow down."

        scene black with effect_4

        scene bg haikei-syokudou1 with effect_4

        "I take a few bites of the stuff."
        # <Souta>
        souta "Hey, this tastes pretty good, actually!"
        # <Souta>
        souta "I think I'll buy some of this stuff when I get back to Tokyo ..."
        "The stirfry's all gone a few seconds later.  Man, that hit the spot."
        "Now that lunch is over, I find myself staring out the window."

        scene bg haikei-sora2-3 with effect_4

        "... man, it looks nice out there."

        # select "`... let's head outside.",*sotonideru,"`... no, gotta go back and keep studying.",*heyamodori
        window show
        menu:
            "... let's head outside.":
                jump sotonideru
            "... no, gotta go back and keep studying.":
                jump heyamodori
        window hide

        return

    label sotonideru:

        $ mirai_points += 1

        "It's just too good a day to be wasting inside.  Okay, time to head out to the courtyard."

        jump akugayamasan

        return

    label heyamodori:

        $ sakura_points += 1

        "Yeah, I'll admit it's tempting, but I've got bigger fish to fry.  Gotta head back and keep studying."

        jump otukaremitaidane

        return

    label otukaremitaidane:
        scene black with effect_4
        $ var_13 = 1
        scene bg haikei-heya5 with effect_4

        $ var_9 = 1
        $ var_10 = 1
        # <Souta>
        souta "Man, I'm tired ... but hey, I'm through with Math II!"
        # <???>
        unknown "Sounds like you've been working hard, huh kid?"
        # <Souta>
        souta "...!"
        stop music
        play music bgm_152

        show sakura 1 at center with effect_10
        "I whirl to face this sudden intrusion ..."
        "... only to find a certain girl with shoulder-length brown hair smiling at me."
        # <Souta>
        souta "S-Sakura?!  Um, what the heck are you doing in my room?"
        show sakura 11 at center with effect_8
        # <Sakura>
        sakura "Mwahaha!  What a surprise, huh?"
        # <Sakura>
        sakura "I asked Dr. Kugayama where you were and he told me, so ... voila!"
        # <Souta>
        souta "THAT DOESN'T ANSWER MY QUESTION."
        # <Souta>
        souta "... or let me guess.  You've come to mess with my studies, haven't you?"
        # <Sakura>
        sakura "Oh, come on, don't tell me you've forgotten already?  I came to HELP you, silly!"
        
        # select "`Oh yeah, that's right ...",*yes,"`Wait, really?",*no
        window show
        menu:
            "Oh yeah, that's right ...":
                jump yes
            "Wait, really?":
                jump no
        window hide

        return

    label yes:

        $ sakura_points += 1
        $ sakura_b_points += 1

        # <Souta>
        souta "Oh yeah, that's right, you did say something like that yesterday ..."

        jump koreyatte

        return

    label no:
        # <Souta>
        souta "Wait, really?  I don't remember agreeing to anything like that ..."
        show sakura 5 at center with effect_8
        # <Sakura>
        sakura "HEY!  Cut that out!  You DID agree to let me help you, and you know it!"
        # <Souta>
        souta "Yeah, I know, sorry, sorry."

        jump koreyatte

        return

    label koreyatte:
        # <Souta>
        souta "Anyway, here, give this a shot."
        "I pick up my Math III workbook from my desk and give it to her."
        show sakura 5 at center with effect_8

        # <Sakura>
        sakura "... math, huh ..."
        # <Sakura>
        sakura "Well, I'm not that good at it, but ..."
        # <Sakura>
        sakura "Let's have a look ..."
        "And then she bravely cracks the book open and starts doing battle with the problem sets therein."
        "At first, I try to pay no heed, but eventually curiosity wins over and I start stealing glances at her as I pretend to study."
        # <Souta>
        souta "(... and so our heroine sets forth to vanquish the evil of integral calculus ...)"
        show sakura 4 at center with effect_8

        # <Sakura>
        sakura "Hmmm ..."
        # <Souta>
        souta "(Sir, our heroine has not yet begun to fight!)"
        show sakura 16 at center with effect_8

        # <Sakura>
        sakura "Um ... uh ... ummmmm ..."
        # <Souta>
        souta "(Our heroine is charging up her rage gauge!)"
        # <Sakura>
        sakura "..."
        show sakura 2 at center with effect_8

        # <Sakura>
        sakura "AAAAARRRRRGHHHH!!!"
        # <Souta>
        souta "(Math wins.  FATALITY.)"

        show sakura 12 at center with effect_8

        # <Sakura>
        sakura "Oh my God, what in the world are you studying?!  This stuff is WAY hard!"
        # <Sakura>
        sakura "Wait, um ... is it, uh ... possible that you might actually be, uh, really smart?"
        # <Souta>
        souta "And by 'possible', I take that to mean that you thought I was a TOTAL RETARD?"
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "You got it!"
        # <Souta>
        souta "... damn it, NOW I'M GETTING MAD."
        # <Souta>
        souta "Sorry, but I happen to be in the top 20 nationwide, thank you very much."
        show sakura 18 at center with effect_8

        # <Sakura>
        sakura "NO WAY!  I don't believe it!"

        show sakura 16 at center with effect_8

        # <Sakura>
        sakura "Ah, yes, a doctor's grandson you are.  Surprising that you've inherited some brains it is not!"
        # <Souta>
        souta "AND STOP TALKING LIKE YODA!"

        show sakura 1 at center with effect_8

        # <Sakura>
        sakura "So tell me, what're you going to be majoring in in college?"
        # <Souta>
        souta "Oh, premed, at least for now."
        show sakura 16 at center with effect_8

        # <Sakura>
        sakura "Ugh!  Get OFF it!"
        # <Sakura>
        sakura "Don't tell me you're one of those smart guys who just says 'maybe premed' because he doesn't really know what he wants to do?"
        # <Souta>
        souta "Um, no, I really DO want to be a doctor."
        show sakura 6 at center with effect_8

        # <Sakura>
        sakura "Heh, well, it's no wonder you can solve tough math problems like this, then, I guess."
        show sakura 12 at center with effect_8

        # <Sakura>
        sakura "Now you're making me feel really stupid ..."
        # <Souta>
        souta "... but aren't you?"
        show sakura 5 at center with effect_8

        # <Sakura>
        sakura "You're just trying to bait me now, aren't you?"
        # <Souta>
        souta "Whatever do you mean?"
        # <Souta>
        souta "I just said what I really felt, that's all."
        # <Sakura>
        sakura "Oh, wow, you REALLY resent the fact that I thought you were an idiot, huh ..."
        show sakura 6 at center with effect_8

        # <Sakura>
        sakura "Oh, wow!  You've got a Home Ec book!"
        "And Sakura fishes out Marthazilla's Marvelous Masterpiece from my nauseating mountain of workbooks."
        show sakura 1 at center with effect_8

        # <Sakura>
        sakura "Hmm, hard to remember that nowadays, they make boys take Home Ec too ..."
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "Whoa!  Chicken stew!  I love this stuff!"
        show sakura 6 at center with effect_8

        # <Sakura>
        sakura "Oh my God, I've never seen such an elaborate recipe for it!"
        # <Sakura>
        sakura "Man this is great!  I need to get myself a copy of this for myself ..."
        # <Souta>
        souta "You can photocopy the whole thing if you want."
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "No kidding?  Woohoo!  I'll do that afterwards, then."
        # <Souta>
        souta "Why don't you save me a lot of trouble and go do it right now?"
        show sakura 5 at center with effect_8

        # <Sakura>
        sakura "Hey, why're you grumbling as if I'm in the way?"
        # <Souta>
        souta "Because you ARE in the way, and I've got this TON of homework still to finish, obviously!"
        play sound koukaon_g2
        # TODO: earthquake effect
        # quake 5,0.3
        "I smack my pile of workbooks in frustration."
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "WHAT?!  Ahahahahahaha!  How come you've got so much?!"
        # <Sakura>
        sakura "You really ARE an idiot!"
        # <Souta>
        souta "Sure, whatever!  And you're really not helping me here, so just get out, get out!"
        "I brush her off with a rough motion of the hands."
        show sakura 5 at center with effect_8

        # <Sakura>
        sakura "Hmmmmmm ..."
        "Oh, great.  NOW what harebrained scheme has she thought up?"
        show sakura 6 at center with effect_10
        show sakura 11 at center with effect_10

        # <Sakura>
        sakura "Ahahahaha, are you SURE you want me to leave?"
        # <Souta>
        souta "What the hell, man!"
        # <Sakura>
        sakura "Or ... do you need help ... with Home Ec?"
        # <Souta>
        souta "...!"
        "DAMN IT, SHE'S FOUND MY WEAK POINT AND HIT IT FOR MASSIVE DAMAGE."


        # <Sakura>
        sakura "Mwahahahahaha!  What will you do NOW, huh kid?"
        "... am I just imagining it, or is that laughter of hers downright DEMONIC?"
        "Goddamn it ... the little she-demon's got me cornered ..."
        # <Sakura>
        sakura "What'll it be, eh?"
        # <Souta>
        souta "(Damn it ... I feel like throwing up right now ...)"
        # <Souta>
        souta "... I'd be grateful for your help, Miss Sakura."
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "Hahaha, yes, yes, teach you I shall!"
        # <Souta>
        souta "(Argh!  Am I just going to give this one up without a fight?!)"

        # select "`Yeah, I've got no choice.",*sunao,"`No way, I gotta resist!",*iyagarase
        window show
        menu:
            "Yeah, I've got no choice.":
                jump sunao
            "No way, I gotta resist!":
                jump iyagarase
        window hide

        return

    label sunao:

        $ sakura_points += 1
        $ sakura_b_points += 1

        "In the end, best to let discretion be the better part of valor."

        jump yosiowari

        return

    label iyagarase:

        $ sakura_points += 2

        # <Souta>
        souta "All right, then can you help me out with the chemical structure behind the lipophilic properties of this soap?"
        show sakura 4 at center with effect_8

        # <Sakura>
        sakura "Um, Souta?  Are you ENJOYING being difficult, now ...?"
        # <Souta>
        souta "Oh, more or less."
        show sakura 5 at center with effect_8

        # <Sakura>
        sakura "You big meanie!"
        # <Sakura>
        sakura "Fine, then I'm not gonna help you, then!"
        # <Souta>
        souta "Sorry, sorry ..."
        # <Souta>
        souta "I'd be most honored if you could help me with the cooking stuff, Milady Sakura."
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "Ahahaha, your wish is granted, knave!"

        jump yosiowari

        return

    label yosiowari:

        scene black with effect_4

        scene bg haikei-heya5 with effect_4

        show sakura 1 at center with effect_10
        # <Sakura>
        sakura "... all right, everything's all done!"
        # <Souta>
        souta "Oh my God.  You really ARE a good cook."
        show sakura 4 at center with effect_8

        # <Sakura>
        sakura "What, did you expect me to be horrible or something?"
        show sakura 1 at center with effect_8

        # <Sakura>
        sakura "Sorry to let you down, then.  I've lived by myself before, so yeah, I've had tons of practice cooking."
        # <Sakura>
        sakura "And besides, I really like doing it!"
        # <Souta>
        souta "Really?  Then do you have any signature dishes, ones you do really well?"
        show sakura 11 at center with effect_8

        # <Sakura>
        sakura "Hehehehe!  So the student FINALLY asks the right question!"
        # <Sakura>
        sakura "I make a mean SPAGHETTI AND MEAT SAUCE!"
        "..."
        "A heavy silence comes crashing down around us."
        "Spaghetti and meat sauce?  Um, but the spaghetti's just dried noodles and the meat sauce comes in cans?"
        "And for crying out loud, the stuff doesn't even taste all that special when a real Italian restaurant does it."
        # <Sakura>
        sakura "I'll have to make it for you when we have a chance ..."
        # <Sakura>
        sakura "... whaddaya think?  Dinner tonight, maybe?"
        # <Souta>
        souta "Um, I think that would be way too heavy, to be honest ..."
        # <Sakura>
        sakura "Okay, fair enough, then how about lunch?"
        # <Souta>
        souta "... do you want me to try it out THAT badly?"
        # <Sakura>
        sakura "Ehehehe, actually, yeah!"
        # <Souta>
        souta "Um, well ..."
        # select "`... if it'll get me out of making lunch.",*hirumesitukuranai,"`... um, I'm kind of scared.",*kowaimonomitasa
        window show
        menu:
            "... if it'll get me out of making lunch.":
                jump hirumesitukuranai
            "... um, I'm kind of scared.":
                jump kowaimonomitasa
        window hide

        return

    label hirumesitukuranai:

        $ sakura_points += 1
        $ sakura_b_points += 1

        show sakura 5 at center with effect_8

        # <Sakura>
        sakura "Um, that's kinda insulting, you know."
        # <Sakura>
        sakura "What do you think I am, chopped liver?"
        # <Souta>
        souta "More or less."
        # <Sakura>
        sakura "Oh for crying out LOUD!  You'll see -- when you have it you'll be BEGGING for more, I promise you that!"

        jump bangohanjikan
        return

    label kowaimonomitasa:

        $ sakura_points += 1

        show sakura 5 at center with effect_8
        # <Sakura>
        sakura "Oh, shut up, you!"
        # <Sakura>
        sakura "It REALLY is delicious, I swear!"
        # <Souta>
        souta "Um, but what's so hard about dried noodles and canned sauce ..."
        # <Sakura>
        sakura "Oh for crying out LOUD!  You'll see!"
        # <Sakura>
        sakura "When you have it you'll be BEGGING for more, I promise you that!"

        jump bangohanjikan

        return

    label bangohanjikan:
        show sakura 1 at center with effect_8

        # <Sakura>
        sakura "Oh, right, speaking of which, it's almost dinner time!"
        # <Souta>
        souta "What?  No way!"
        # <Sakura>
        sakura "Um, you may already know this, but lights-out is at 9.  That means that by 7 you have to be eating dinner, usually."
        # <Souta>
        souta "Huh, that's kind of a pain."
        show sakura 9 at center with effect_8

        # <Sakura>
        sakura "Tell me about it!  I never get to watch my favorite late-night TV shows, no thanks to that!"
        show sakura 1 at center with effect_8

        # <Sakura>
        sakura "Anyway, they'll get mad if I don't get back there soon, so I'm going to have to take off now."
        "She says with a smile, standing up as she does so."
        # <Souta>
        souta "Okay, well then, see you around."

        show sakura 11 at center with effect_8
        # <Sakura>
        sakura "Yeah, see you later!"
        hide sakura with effect_10
        "With a wide grin on her face and an energetic wave of the hands, she leaves my room."
        "... really, man, late-night TV shows?  Gourmet cooking?"
        "Is she REALLY sick enough to be hospitalized here?"
        "There's something awfully odd about her ..."

        jump najindakagi

        return

    label akugayamasan:
        scene black with effect_4
        $ var_12 = 1
        scene bg haikei-niwa4 with effect_4
        show mirai 14 at center with effect_10

        # <Souta>
        souta "Oh, hey!"
        # <Mirai>
        mirai "Ah, Mr. Kugayama!  Good to see you again, sir."
        # <Rin>
        rin "Meow!"
        # <Mirai>
        mirai "Ahahaha, how cute, Rin's saying hi to you!  It looks like you've made yourself a lifelong furry friend, ahaha!"
        "And, well, Rin's in the same damn ENVIABLE position he was in when last we met."
        "Does he like her boobs THAT much ...?"
        # <Rin>
        rin "Meeeeeeow!"
        "Well, I guess I have my answer ... and MAN, that cat's a pervert."
        "Not, uh, that I blame him?"
        # <Mirai>
        mirai "Hmm, but how did you know that I come here often, sir?"
        # <Souta>
        souta "Well, you told me where Rin's favorite spots were yesterday, so I figured if I went around I might bump into you ..."
        show mirai 16 at center with effect_8

        # <Mirai>
        mirai "Ah, I see I see ... but still ... that makes me kind of happy ... that you would come and see me ..."
        # <Souta>
        souta "Well ... uh ... you know ... I don't have anyone else to talk to, so ..."
        # <Mirai>
        mirai "O-of course!"
        "She gets embarrassed so easily that ... well, man, it's starting to rub off on me, too ..."
        # <???>
        unknown "Well, if it isn't Souta!"

        # select "`Hey, it's Sakura!",*a,"`Oh God, no, not Sakura!",*ge
        window show
        menu:
            "Hey, it's Sakura!":
                jump a
            "Oh God, no, not Sakura!":
                jump ge
        window hide

        return

    label a:
        jump miagerutosakura
        return

    label ge:

        $ mirai_points += 1

        jump miagerutosakura
        return

    label miagerutosakura:
        "And when I look up, sure enough, it's Sakura, standing there on the walkway."
        # <Sakura>
        sakura "Just stay where you are, and I'll be right with you soon, okay?"
        # <Souta>
        souta "WHAT?!"
        # <Souta>
        souta "You really don't have to make the effort!"

        scene black with effect_4
        stop music
        play music bgm_152
        scene bg haikei-niwa4 with effect_4

        show sakura 11 at soft_left with effect_10
        show mirai 1 at soft_right with effect_10
        # <Sakura>
        sakura "Um, Souta, what are you lazing away out here for?"

        show sakura 5 at soft_left with effect_8
        # <Sakura>
        sakura "You've got homework to do, and you can't be slacking off, you know!"
        # <Souta>
        souta "I know, I'm just taking a little break right now, that's all."
        show mirai 5 at soft_right with effect_8

        # <Souta>
        souta "Because unlike you, I actually have things I need to be doing."
        # <Sakura>
        sakura "Oh get OFF it!  I'll have you know I've got all sorts of appointments, thank you very much!"
        # <Sakura>
        sakura "I'm not exactly lazing around all day either!"
        show mirai 7 at soft_right with effect_10
        show mirai 6 at soft_right with effect_8
        # <Souta>
        souta "Hmph ..."

        show sakura 4 at soft_left with effect_8
        # <Sakura>
        sakura "You don't believe me, do you?!"
        show mirai 10 at soft_right with effect_8
        stop music
        # <Mirai>
        mirai "Um, uh, sir!"

        show sakura 18 at soft_left with effect_8
        # <Souta & Sakura>
        souta_sakura "WHOA!"
        # TODO: earthquake effect
        # quake 8,1.0
        show mirai 5 at soft_right with effect_8
        # <Souta>
        souta "M-Mirai ... man, you gave me a start ..."
        # <Mirai>
        mirai "Um ... uh ... I'm so sorry ..."

        play music bgm_152
        show sakura 12 at soft_left with effect_8
        # <Sakura>
        sakura "Hey, Souta, who's this?"
        # <Souta>
        souta "Um, well ..."
        show mirai 4 at soft_right with effect_8

        # <Mirai>
        mirai "Um, uh ... my name is Mirai, miss ..."
        show sakura 13 at soft_left with effect_8

        # <Sakura>
        sakura "Ehehe, Mirai, huh?  My, that's a cute name ..."
        # <Sakura>
        sakura "I'm Sakura Ayase."
        # <Sakura>
        sakura "But my name actually has nothing to do with cherry blossoms, and instead it has this other etymology altogether ..."
        # <Sakura>
        sakura "... and it's pretty obscure, and ..."
        # <Souta>
        souta "... um, nobody's ASKING about the etymology of your name, Sakura ..."
        # <Sakura>
        sakura "... and, uh, anyway, just call me Sakura, okay?"
        show mirai 3 at soft_right with effect_8

        # <Mirai>
        mirai "M-Miss Sakura ... pleased to meet you ..."
        show sakura 1 at soft_left with effect_8

        # <Sakura>
        sakura "Friend of yours, Souta?"
        # <Souta>
        souta "Yeah, well, something like that."

        # <Sakura>
        sakura "Oh, wow, smooth operator, aren't you?"
        # <Sakura>
        sakura "To be reeling in such a cute one in only a day, you know?"
        # <Souta>
        souta "WHAT THE HELL ARE YOU TALKING ABOUT?!"
        # <Sakura>
        sakura "Now now, I never said it was a bad thing, did I ..."
        # <Sakura>
        sakura "... oh, and speaking of which, what's our little friend's name, Mirai?"
        show mirai 8 at soft_right with effect_8

        # <Mirai>
        mirai "Huh?!"
        # <Souta>
        souta "Um, Sakura, don't change subjects on us like that -- you're just confusing her."
        show sakura 10 at soft_left with effect_8

        # <Sakura>
        sakura "Oh, right, sorry, sorry, my bad."
        show sakura 9 at soft_left with effect_8

        # <Sakura>
        sakura "Um, anyway, I just wanted to ask ... what's that cat's name?"
        "She says as she gestures toward the cat cuddled in Mirai's arms.  And boobs."
        show mirai 4 at soft_right with effect_8

        # <Mirai>
        mirai "Oh ... yes, right!"
        # <Mirai>
        mirai "His name is Rin, miss."
        show sakura 13 at soft_left with effect_8

        # <Sakura>
        sakura "Rin, huh?  That's cute, too ..."
        # <Sakura>
        sakura "Here kitty kitty ... c'mon Rin, come to me ..."
        "Usually, cats will cower in fear of a stranger.  But THIS perverted guy?  He just makes the leap onto Sakura's chest.  WITH NO HESITATION AT ALL."
        # <Souta>
        souta "(... now, what will Pervert Cat do?  How will he respond ...?)"

        stop music
        "Then my eyes meet with Rin's ... and a wordless line of communication, transcending the species barrier, secured and encrypted only FOR MEN BY MEN, opens up between us."

        # <Souta>
        souta "(Status report?)"
        # <Rin>
        rin "(Forsooth, I shall henceforth render my judgment.)"
        # <Souta>
        souta "(Roger.)"
        # <Rin>
        rin "(I say verily unto thee, 'tis not as satisfying, pillowing with this vixen's udders.)"
        # <Rin>
        rin "(Mirai, as I am sure thou already knowest, reigns supreme in this regard.)"
        # <Souta>
        souta "(So in other words, Mirai's hiding her most bountiful assets, whereas with Sakura what you see is what you get?)"
        # <Rin>
        rin "(Oho!  Thou hast also divined this, my comrade?  Thou art truly wise beyond thy years!)"
        # <Souta>
        souta "(Anyway, thanks a lot for the intel.  Over and out.)"
        # <Rin>
        rin "(Thou art most welcome.  I shall be returning to my prior roost.  Adieu.)"
        play music bgm_152

        "And with that, Rin leaps from Sakura's arms right back into Mirai's."
        show sakura 6 at soft_left with effect_8
        show mirai 8 at soft_right with effect_8

        # <Mirai>
        mirai "Eek!"
        "The problem is, Mirai wasn't expecting this, and now she's starting to topple backwards from the impact."

        # select "`Watch out!",*abunai,"`Mirai!",*mirai
        window show
        menu:
            "Watch out!":
                jump abunai
            "Mirai!":
                jump mirai
        return

    label abunai:

        $ mirai_points += 2

        # <Souta>
        souta "Watch out!"
        "And with speed I didn't even know I possessed, I catch her before she falls."
        # TODO: earthquake effect
        # quake 5,1.0
        show mirai 10 at soft_right with effect_8
        # <Mirai>
        mirai "Eek!"
        # <Souta>
        souta "A-are you okay?"
        "Just in time, too.  I got her, though -- she's not falling anytime soon."
        show mirai 7 at soft_right with effect_8

        # <Mirai>
        mirai "Y-y-y-y-y-yessir ..."
        # <Souta>
        souta "Oh, good, good ..."
        # <Mirai>
        mirai "Uh ... um ... th-th-th-thank you very much, s-s-s-s-sir ..."
        "Now she's blushing harder than I've ever seen her blush before, AND on top of that she looks like she's about to curl up in the fetal position."
        show sakura 4 at soft_left with effect_8
        # <Sakura>
        sakura "Um, Souta?  Just how long are you planning on groping her like that?"
        "Only then do I realize that I'm holding her tight, arms wrapped around her back."
        # <Souta>
        souta "S-s-s-s-s-s-sorry!"
        "I sputter as I let her go."

        show mirai 5 at soft_right with effect_8
        # <Mirai>
        mirai "N-no, please, don't apologize ..."
        "She manages to whisper, still blushing furiously."
        # <Mirai>
        mirai "Um, well, uh, see ... it's my fault for losing my balance anyway ..."
        # <Souta>
        souta "No, this is all HIS fault!"
        jump rintoriage

        return

    label mirai:

        $ mirai_points += 1

        # <Souta>
        souta "Mirai!"
        play sound koukaon_g2
        show mirai 10 at soft_right with effect_8
        # <Mirai>
        mirai "Owwwwww!"
        # TODO: earthquake effect
        # quake 10,1.0
        "... well, that didn't work.  If anything, she just fell FASTER because I called her name like that."
        # <Souta>
        souta "A-are you okay?"
        "I say as I extend a hand to her."
        show mirai 5 at soft_right with effect_8

        # <Mirai>
        mirai "Th-thank you very much ..."
        "She grasps my hand, and I help her up to her feet."
        # <Souta>
        souta "Now then ..."
        jump rintoriage

        return

    label rintoriage:
        "I proceed to pluck Rin from Mirai's arms, and hold him up to my face."
        # <Rin>
        rin "Meow, meow, MEOW!"
        # <Souta>
        souta "For crying out loud, man, that was REALLY dangerous of you!  What were you thinking?!"
        # <Rin>
        rin "Meeeeeow ..."
        "He looks kind of depressed now ..."
        "I've been getting awfully suspicious about this: can this guy understand human speech?  Is it possible ...?"
        # <Rin>
        rin "Meeeooooowwwww ..."
        "... naaaah.  He just doesn't like being held by another dude, that's all."
        show mirai 1 at soft_right with effect_8

        # <Mirai>
        mirai "Wow, you like cats a lot, don't you sir?"
        # <Mirai>
        mirai "I mean, the way you hold him ... you look like you've done this before, sir."
        # <Souta>
        souta "Oh, uh, really?"
        show sakura 6 at soft_left with effect_8

        # <Sakura>
        sakura "Yeah, I'm pretty surprised myself -- I'd have bet that you HATED animals ..."
        # <Souta>
        souta "Do you ALWAYS assume the worst about other people, Sakura, or is it just me?"
        show sakura 5 at soft_left with effect_8

        # <Sakura>
        sakura "Well, how come you're always so RUDE to me, and so MEAN, huh?  And how come you TEASE me so much, huh?!"
        show mirai 7 at soft_right with effect_8

        # <Souta>
        souta "Well, because your role in life is to react comically when teased, that's all.  That's your character type right there."
        # <Sakura>
        sakura "But ... but ... but ... THAT'S REALLY MEAN!"
        # <Souta>
        souta "That's right, I'M REALLY MEAN."
        show mirai 5 at soft_right with effect_8

        # <Mirai>
        mirai "Um, uh ... please ... please don't fight with each other ... sir ... miss ..."
        # <Souta>
        souta "Yeah, you're right, there's no point in acknowledging the existence of someone like her ..."
        show sakura 2 at soft_left with effect_8

        # <Sakura>
        sakura "WHAT DID YOU SAY?!"
        # <Souta>
        souta "Daaaah!  Just SHUT UP and stop interrupting me, will you?!"
        play sound koukaon_g
        show sakura 18 at soft_left with effect_8

        # <Sakura>
        sakura "Mmph mmph mmph mmph MMPH!!!"
        # TODO: earthquake effect
        # quake 4,0.3
        # TODO: earthquake effect
        # quake 4,0.3
        "I clamp a hand like a vise over Sakura's mouth."
        show mirai 2 at soft_right with effect_8

        # <Mirai>
        mirai "Ahaha, you two must be really close, yes?"
        # <Souta>
        souta "Um, Mirai, HOW IN THE WORLD could you come to such a conclusion?"
        show sakura 11 at soft_left with effect_8

        # <Sakura>
        sakura "That's right, we're REAAAAAAAAALLY close!"
        # <Souta>
        souta "SHUT!  THE!  HELL!  UP!!!"
        show mirai 1 at soft_right with effect_8

        # <Mirai>
        mirai "... speaking of which, may I ask ... what your relationship is with her?"
        # <Souta>
        souta "Uh ..."

        pause 0.3
        # select "`... she's a friend.",*tomodati,"`... she's my partner.",*aikata
        window show
        menu:
            "... she's a friend.":
                jump tomodati
            "... she's my partner.":
                jump aikata
        return

    label tomodati:

        $ mirai_points += 1

        # <Souta>
        souta "Yeah, she's a friend of mine."
        # <Souta>
        souta "I met her not long before I met you, right here, actually."
        show sakura 1 at soft_left with effect_8
        # <Sakura>
        sakura "Yeah, that's right, the first day he arrived, even!"
        jump itokoomou

        return

    label aikata:

        $ mirai_points += 1

        # <Souta>
        souta "She's my partner."
        show mirai 5 at soft_right with effect_8

        # <Mirai>
        mirai "Wha-?!"
        # <Souta>
        souta "We're two halves of a standup comedy troupe, and ..."
        # <Souta>
        souta "... as you can see, we're busy practicing our routines in real life, too."
        show mirai 8 at soft_right with effect_8

        # <Mirai>
        mirai "Wow, that's amazing!"
        show sakura 2 at soft_left with effect_8

        # <Sakura>
        sakura "Souta, stop that AT ONCE!!!  And Mirai, PLEEEEEEASE don't fall for his tricks!"
        # <Souta>
        souta "See?  Wasn't that a beautiful comeback on her part right there?"

        show mirai 7 at soft_right with effect_8
        # <Mirai>
        mirai "Um, sir ... you're lying, aren't you ...?"
        # <Souta>
        souta "I guess you saw through it, huh ...?"
        # <Mirai>
        mirai "Well, to be honest you had me fooled ... but only for a second or so."
        show sakura 12 at soft_left with effect_8

        "Sakura looks so amazed by this last that she just snaps her mouth shut."
        show sakura 1 at soft_left with effect_8

        # <Mirai>
        mirai "Then, may I ask ... really, what is your relationship with her?"
        # <Souta>
        souta "We're just acquaintances, more or less."
        # <Souta>
        souta "I met her not long before I met you, right here, actually."
        jump itokoomou

        return

    label itokoomou:
        show mirai 8 at soft_right with effect_8
        # <Mirai>
        mirai "Oh, wow, is that really true, sir?"
        # <Mirai>
        mirai "I thought you two were cousins, or something like that, to be perfectly honest with you ..."
        # <Souta>
        souta "What?  Really?  Why's that?"

        show mirai 4 at soft_right with effect_8
        # <Mirai>
        mirai "Because, well ... you two do seem so very close, and ..."
        show sakura 11 at soft_left with effect_8

        # <Sakura>
        sakura "Really?  REALLY?"
        # <Souta>
        souta "Sakura.  Why the heck are you getting so excited about this ...?"
        "I mean, look at her, she looks really tense, like she's about to explode or ..."
        show mirai 3 at soft_right with effect_8

        # <Mirai>
        mirai "Yes, in fact, at first I thought she was your little sister!"
        stop music
        # TODO: add monochrome negative
        pause 3.0
        camera master:
            negative_off
        with effect_10
        show sakura 4 at soft_left with effect_8

        # <Sakura>
        sakura "Um ... Mirai ...?"

        show mirai 2 at soft_right with effect_8
        # <Mirai>
        mirai "Yes, miss?"
        # <Souta>
        souta "(Yep.  She's going to explode.  FOR REAL.)"

        play music panic

        show sakura 2 at soft_left with effect_10

        # <Sakura>
        sakura "NO MATTER HOW I MIGHT LOOK, I'M REALLY REALLY REALLY 22 YEARS OLD!!!"
        # TODO: earthquake effect
        # quake 12,1.0
        "Um, I'm not going to bring this up right now, but the way she phrased her statement TOTALLY DEFEATED the point she was trying to make here ..."
        show mirai 8 at soft_right with effect_8

        # <Mirai>
        mirai "Wha-?!"
        # <Mirai>
        mirai "I'm so sorry, ma'am!  I swear, you look so much younger, so ..."
        # <Souta>
        souta "(Out of the frying pan and into the fire, man ...)"
        show sakura 2 at soft_left with effect_8

        # <Sakura>
        sakura "OH FOR CRYING OUT LOUD!!!"
        scene black with effect_4
        "... oh great, Mirai's doomed herself to hours of Sakura lecturing her now ..."
        "I mean, generally speaking, it's a good idea to steer well clear of your fellow conversant's greatest insecurity."
        "And it's NOT A GOOD IDEA to take such a vicious stab at that insecurity (however unintentional!)."
        "It's already gotten quite dark out by the time Sakura so much as pauses for breath in her tirade."
        scene bg haikei-niwa4 with effect_4
        show sakura 4 at soft_left with effect_10
        show mirai 11 at soft_right with effect_10

        # <Souta>
        souta "Um, Sakura, it's 6:00 already.  Kinda getting late here ..."
        show sakura 18 at soft_left with effect_8

        # <Sakura>
        sakura "WHAT?!  No way!  Are you serious ...?!"
        # <Sakura>
        sakura "But I was gonna meet with a friend at 5:30!  Oh, wow, this sucks!  How'd this happen?!"
        # <Souta>
        souta "Um, you've been lecturing us for well over an hour, THAT'S HOW?"
        # <Sakura>
        sakura "Bad bad bad!  She's gonna KILL me!"
        show sakura 12 at soft_left with effect_8

        # <Sakura>
        sakura "S-s-s-see you around, Souta, Mirai!"
        hide sakura with effect_10

        "And she goes sprinting into the hospital, an expression of utter horror plastered on her face."

        stop music
        play music bgm_151
        # <Souta>
        souta "You okay there, Mirai?"

        hide mirai with effect_8
        show mirai 5 at center with effect_10

        # <Mirai>
        mirai "Yes sir ... and besides, it's my fault ..."
        "She looks like she's going to burst into tears any moment now ..."
        show mirai 7 at center with effect_8

        # <Mirai>
        mirai "I've made a decision, sir!"
        # <Souta>
        souta "Huh ...?"
        # <Mirai>
        mirai "From now on, I will not say anything about anybody's age!"
        # <Souta>
        souta "Ahahaha ..."
        "I find myself laughing helplessly at this."
        "She's, a ... bit of a ... total airhead, isn't she ...?"
        # <Souta>
        souta "Nah, I wouldn't worry much -- Sakura's just being way too sensitive about it, that's all."
        # <Souta>
        souta "I wouldn't care if you said any of that stuff to me, for instance -- it all depends on who you're talking to."
        # <Mirai>
        mirai "Hmm, I never knew ..."
        show mirai 4 at center with effect_8

        # <Mirai>
        mirai "And speaking of which, sir, how about you?"
        # <Souta>
        souta "Wha- ... me?"
        # <Souta>
        souta "Well, what you see is what you get -- I'm just a normal high schooler ... 17 years old."
        # <Souta>
        souta "And how old are you, Mirai?"

        show mirai 7 at center with effect_8
        show mirai 6 at center with effect_8
        # <Mirai>
        mirai "Um ... I'm ... uh ..."
        "Damn it, I keep forgetting that she's lost her memory!"
        # <Souta>
        souta "Sorry, sorry!  Never mind, my fault for asking ..."
        show mirai 5 at center with effect_8

        # <Mirai>
        mirai "No sir, it's quite all right ..."
        show mirai 4 at center with effect_8

        # <Mirai>
        mirai "... and in any case, I feel uncomfortable when people tiptoe around me like that ..."
        # <Mirai>
        mirai "... even though it's true that I probably couldn't answer a question like that anyhow, you know ..."
        # <Souta>
        souta "Mirai ..."
        "The warmth and gentleness in her voice is enough to make me breathe a big sigh of relief."
        show mirai 2 at center with effect_8

        # <Mirai>
        mirai "I guess I ought to head back soon too, sir ..."
        # <Mirai>
        mirai "... and in any case, I've kept you from your studies long enough, right ...?"
        # <Souta>
        souta "Yeah, I still have a ton of homework to finish off."
        show mirai 3 at center with effect_8

        # <Mirai>
        mirai "Wow, that's pretty harsh, sir ..."
        # <Souta>
        souta "Tell me about it.  I mean, having to go through 15 books by the end of summer break?  What are they thinking, anyway?"
        show mirai 5 at center with effect_8

        # <Mirai>
        mirai "Oh, wow ... that really IS amazing ..."

        show mirai 2 at center with effect_8
        # <Mirai>
        mirai "Please hang in there, sir!!!"
        # <Souta>
        souta "Heh, somehow it lifts my spirit just to hear you say that ..."
        show mirai 5 at center with effect_8

        # <Mirai>
        mirai "Huh ...?  Oh ... um ... uh ..."
        # <Souta>
        souta "Well, see, when SAKURA says it I just get all annoyed, because it's like she's trying to make fun of me or something."
        # <Souta>
        souta "But you on the other hand ..."
        # <Mirai>
        mirai "... if you really feel that way I feel so sorry for Miss Sakura, sir ..."
        # <Souta>
        souta "... you, on the other hand, I know you really mean it with all your heart.  That's why it lifts my spirit."
        # <Mirai>
        mirai "I ... uh ..."
        "And now she's blushing furiously again."
        "Oh for crying out loud ... I have GOT to stop doing this to her, poor Mirai."
        "... what am I, some sort of sadist ...?"
        # <Souta>
        souta "Well, I'll come around here the next time I'm taking a break from my studies then -- maybe I'll see you again?"
        show mirai 2 at center with effect_8

        # <Mirai>
        mirai "Oh, absolutely, sir!"
        # <Mirai>
        mirai "I'm usually out and about with Rin on most days anyhow, so ..."
        # <Souta>
        souta "Okay, great, I'll come find you then."
        show mirai 1 at center with effect_8

        # <Mirai>
        mirai "I'd love that, sir!  Oh, and I'm heading that way, so I guess this is goodbye for now."
        # <Souta>
        souta "Yeah, see ya later!"
        hide mirai with effect_10

        "I watch her disappear into the hospital, and then head back to my quarters."
        jump najindakagi

        return

    label najindakagi:
        pause 0.8
        scene black with effect_4
        stop music
        play music tamsu03r

        scene bg haikei-heya4 with effect_4
        pause 0.5

        "After plowing through as much of my homework as I can tolerate, I figure it's time for some dinner, and head downstairs."

        scene black with effect_4
        pause 0.3

        # <Souta>
        souta "Huh ..."
        "Usually, the delicious scents of his cooking should be coming from the kitchen area by now, but not today."
        "The lamps aren't even turned on."
        "And he's nowhere in sight."
        # <Souta>
        souta "Huh, well, maybe he's still busy at work?"
        "I flick on the lights."
        scene bg haikei-syokudou1 with effect_10

        "Oh, good, now I'm not going to have to stumble around this place in the dark."
        # <Souta>
        souta "Huh, what's this?"
        "There's a piece of paper sitting on the table.  But the thing is, this is no ordinary paper."
        "It's calligraphy paper, and it's, like, THE SIZE OF A SMALL ROOM.  What the hell, man!"
        "I look down on it and read:"

        pause 0.5
        call screen cinematic_screen( 
                _("Too busy to cook today.  Fend for yourself.\n- D.J. Gramps")
            )
        hide screen cinematic_screen    
        # <Souta>
        souta "WHAT.  THE.  HELL.  IS.  THIS?!"
        # <Souta>
        souta "I have no clue how to cook ..."
        # <Souta>
        souta "... and you could have fit that entire note on a FREAKING POST IT ..."
        # <Souta>
        souta "... AND YOU'RE NOT A FREAKING D.J. IN THE FIRST PLACE!!!"
        # <Souta>
        souta "..."
        "Okay.  Now my throat hurts like hell.  At least I got that out of my system."
        # <Souta>
        souta "Well then, what should I do for dinner ..."
        "Let's come up with a battle plan, then."

        # select "`1. Look around here for something.",*honjisui,"`2. Make do with some ochazuke.",*otyaduke
        window show
        menu:
            "1. Look around here for something.":
                jump honjisui
            "2. Make do with some ochazuke.":
                jump otyaduke
        window hide

        return

    label honjisui:
        scene black with effect_4
        scene bg haikei-daidokoro1 with effect_4

        "I'm inspecting the kitchen area to see if there's anything I can do when I come across a treasure trove of cookbooks!"
        "Huh.  \"The Curry Omnibus\"; \"A Healthier You: The All-Curry Diet\"; \"A Love Affair With Curry\"; \"Curry: Ambrosia of the Gods\"."
        "And then I bravely open up the refrigerator!"
        "Huh.  Carrots; potatoes; onions; pork."
        # <Souta>
        souta "..."
        "Um, Grandpa, this is a little ridiculous, right?"
        "The only thing you can make out of this stuff in the fridge is curry, right?"
        "And all your cookbooks focus SOLELY on curry, right?"
        "AND CURRY'S THE ONLY THING YOU'VE EVER FED ME MY ENTIRE TIME HERE, RIGHT?!"
        scene black with effect_10
        "... all right, I guess curry it is, then ..."
        "... and actually it ends up not turning out too bad."
        jump akapengire

        return

    label otyaduke:
        $ var_8 = 1
        $ sakura_b_points += 1

        # <Souta>
        souta "Oh well ..."
        "Okay, ochazuke then."
        "So here's how you do it: you take a rice bowl (the bigger the better), and fill it with some cooked rice (about 100 gm worth)."
        "Then on top of that, you layer some salt, some sugar, some seafood paste, some rice crackers, some bonito flakes, some dried seaweed, whatever you've got lying around."
        "Season to taste with some soy sauce and maybe a hint of vinegar.  Mix everything up."
        "Then you add some hot water (about 150 ml worth), and ..."
        "... and you stuff it all in your mouth in ONE BIG GULP!"
        # <Souta>
        souta "..."
        scene black with effect_10
        "... well, okay, there was no reason for me to get SO WORKED UP about that, and it wasn't nearly enough anyhow.  Time to go to bed, I think ..."
        jump akapengire

    return
