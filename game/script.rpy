# The Amulet: A Choose-Your-Own-Adventure Body Horror
# Story by Kieran Edwards. Code by Jameson Jones.
# The page-number cues from the original script became the choices and the timer.

label start:
    $ vig_on = False
    $ quick_menu = True
    $ renpy.config.skipping = None
    scene black
    stop music
    window hide
    play music m_suspenseful fadein 3.0
    show screen card("The Amulet: A Choose-Your-Own-Adventure Body Horror", 6.0)
    $ renpy.pause(6.2, hard=True)
    hide screen card
    show screen card("Prologue", 3.6)
    $ renpy.pause(3.8, hard=True)
    hide screen card
    $ vig_on = True
    scene bg night_forest at run_cam with Dissolve(1.5)
    show dust
    play amb s_smooth_cold_wind_looped fadein 2.0 volume 0.6
    play amb2 s_looping_wold_growling fadein 3.0 volume 0.5
    play sound s_wolf_howl_1
    "Can’t go back now."
    with vpunch
    "As you dash through the dark forest, twisted branches tear across your face."
    play sound s_wolf_howl_2 volume 0.8
    "Hungry wolves howl in the distance, constantly drawing nearer despite your best efforts to run away. If they caught you, they would never let you go."
    play sound s_soft_thud
    "In your old life, you recall a friend telling you of a village in Europe, a safe haven for the persecuted like yourself."
    scene bg castle_exterior_forest_edge at slow_push with Dissolve(2.0)
    show fog
    play amb2 s_looping_wold_growling volume 0.8
    "As you reach the forest’s edge, there is no warm light. Rather, an imposing figure in the distance catches your eye."
    play sound s_wolf_howl_3 volume 0.7
    "Stone walls and towers reveal themselves from the fog as you stumble through the detritus on the forest floor. There’s nowhere left to run. This could be it; the break you’re searching for."

    hide dust
    hide fog
    window hide
    scene black with Dissolve(1.0)
    show screen card("Chapter 1", 3.6)
    $ renpy.pause(3.8, hard=True)
    hide screen card
    scene bg castle_exterior_forest_edge at slow_push with Dissolve(1.5)
    show fog
    "Approaching the edifice, you can only imagine it’s a castle of some kind. You’ve been on the run for years, and not once have you seen this location on any map."
    play sound s_soft_thud
    "On the side, you spot a gap in the bricks that might just be big enough to fit through, though you can’t see what’s on the other side."
    play amb2 s_looping_heartbeat volume 0.9
    play sound s_wolf_howl_2
    with hpunch
    "You can hear the rumble of the wolves footsteps now, catching up."
    $ renpy.config.skipping = None
    $ choice = renpy.call_screen("timed_choice", "Do you try to fit through the gap, or continue running around the castle?", [("Try to fit through the gap", "gap"), ("Continue running around the castle", "run")], 20.0)
    if choice == "gap":
        jump p2
    elif choice == "run":
        jump p3
    else:
        jump end_wolves

label p3:
    stop amb2 fadeout 0.5
    play amb2 s_looping_heartbeat volume 1.0
    scene bg castle_exterior_wall_path at run_cam with Dissolve(0.5)
    show fog
    play amb s_looping_wold_growling volume 1.0
    "You can’t risk slowing down, much less to take your chances in a creepy castle. You make a hard right and start running around the castle, the dogs hot on your trail."
    play sound s_soft_thud
    with hpunch
    "Running through the darkness, you trip on an exposed tree root and twist your ankle."
    play sound s_wolf_howl_1
    "Although you try your hardest to continue, struggling to move your leg as you stumble into the night, you can no longer outrun the dogs. You fall and begin crawling, clawing at the ground, tears and dirt in your eyes as you try and force your way forward."
    stop amb2
    play amb2 s_looped_oozing_squelching volume 0.8
    with vpunch
    "You feel something pulling on your leg, dragging you backwards."
    stop amb fadeout 2.0
    "In your last fleeting moments before panic starts to set in, you notice that you don’t feel the sharp teeth of a dog, but something tough, constricting your leg like a snake, or a vine. You give in, closing your eyes and letting go of the dirt that you clung to so hard your hands turned red."
    play sound s_looping_zombie_sound volume 0.5
    "Seconds later, you can feel hot breath on your face."
    call ending("end_eaten", "EATEN ENDING", "s_double_monster_shriek")
    return

label p2:
    stop amb fadeout 0.8
    stop amb2 fadeout 0.8
    hide fog
    play sound s_soft_thud
    scene bg castle_parlor at slow_push with Dissolve(1.5)
    play music m_catacombs fadein 2.0 volume 0.8
    play amb s_fireplace_loop fadein 2.0 volume 0.6
    "You squeeze through the gap, the cold, wet stones jabbing into your skin. You find yourself in some kind of parlor, completely dark besides the fireplace. It offers you some warm, fleeting comfort, until you realize that a lit fireplace means someone lives here."
    play sound s_soft_thud volume 0.4
    "You slowly creep towards the fireplace, fearing that the castle’s resident may hear the creaking of the old floorboards beneath your feet."
    "Even though the fire was young, the air in the room was stale and the floor was covered in so much dust that the room reminded you more of a crypt than a place for conversation."
    show dust
    "You reach the fireplace, now noticing the small candles that surround its mantel."
    show glow_lamp with Dissolve(1.0)
    "You grab one and ignite it, lifting it above your head and letting its light shine throughout the room. In the corner of the room, faintly illuminated by the candlelight, is a portrait of a man. It was leaning against the wall, and was huge, towering above you despite being slanted."
    "The texture of the painting is oily, or rather leathery, like skin. It must have been painted very recently. The man in the portrait was wearing a faded, dark brown leather trench coat, and a stern face. He had a thick, black beard, and pink skin."
    "What catches your attention most is the necklace he is wearing, or more specifically, the eyeball shaped amulet attached to the necklace. An eerie yet somehow nostalgic chill crawls down your spine. Where have you seen that amulet before?"
    play sound s_hard_thud
    with vpunch
    "Suddenly, your concentration is broken when a loud thud comes from the room above you."
    play sound s_long_monster_growl
    play amb2 s_looping_chains_dragging fadein 1.0 volume 0.6
    "You hear an inhuman groan, chains rattling behind thunderous footsteps."
    menu:
        "Do you leave the way you came, or go to investigate?"
        "Leave the way you came":
            jump p4
        "Go to investigate":
            jump p6

label p4:
    stop amb2 fadeout 0.5
    play sound s_soft_thud
    "Quickly, you run back across the room and start carefully fitting yourself through the gap, making sure not to extinguish your candle."
    play sound s_soft_thud volume 0.7
    "Just as you slip through, you hear the door to the room creak open."
    hide glow_lamp
    hide dust
    stop amb fadeout 1.0
    scene bg castle_exterior_forest_edge at slow_push with Dissolve(1.5)
    show fog
    play amb s_smooth_cold_wind_looped fadein 1.0 volume 0.5
    play amb2 s_looping_wold_growling volume 0.4
    "Now back outside, you take stock of your surroundings. The dogs have dispersed for now, but they will be back once they pick up your scent."
    scene bg castle_exterior_wall_path at run_cam with Dissolve(0.8)
    show fog
    "Remembering the map your old friend showed you all those years ago, you go right, running alongside the old castle’s old, vine-covered walls."
    play sound s_looped_oozing_squelching volume 0.5
    "Out of the corner of your eye, you see something creeping towards you: probably just a snake."
    play sound s_soft_thud
    with hpunch
    "With your attention divided, you trip on an exposed tree root, barely holding on to the candle. “Weird,” you think, you were sure the path forward was clear."
    play amb2 s_looped_oozing_squelching volume 0.7
    "As you try to get up, you feel something gripping your leg. Quickly turning on your back, you realize that the thing that was following you was no snake."
    with hpunch
    "You struggle against the vines as you try to get back on your feet, but they tug back harder. You try to claw at them with your free hand, but the tree branch you tripped on is now wrapped around your hand."
    hide fog
    stop amb2
    scene bg castle_exterior_vine_wall at slow_push with Dissolve(1.2)
    play sound s_gurgling_churning_sound volume 0.6
    "As you are brought to your nears, you face the ruined, mossy castle wall, the vines drooping and twisted in an ominous, face-like pattern."
    play sound s_whooshy_catch_on_fire_sound
    show glow_fire with Dissolve(0.4)
    play amb2 s_intense_fire_burning_loop fadein 1.0 volume 0.8
    with flash_w
    "Out of options, you use the candle to light your coat on fire, quickly wrangling your free hand out."
    play sound s_long_monster_growl volume 0.5
    "As the fire spreads down your coat, the tree branch shrinks away with a wooden groan, loosening its grip on your other arm. You wrap the flaming coat around the vines surrounding your legs, catching both the vines and your jeans on fire."
    "You take your jeans off, tossing them aside, in front of the wall."
    with vpunch
    "The flame ignited the hanging vines, quickly moving up the side of the wall."
    play sound s_double_monster_shriek
    scene bg castle_exterior_burned_mural at slow_push with Dissolve(1.2)
    "As the plants fell away with a shriek, you notice that they were covering an old mural. Although the paint was faded and chipped, the fire made it shine brilliantly."
    play sound s_dark_magic_glimmer_sound volume 0.6
    "On the left, you see an image of a group praising an amulet. Could it be the same one you had seen before? The next image is of a man, large and donned in black cloth, holding the amulet in his hand, while the group looks on in terror."
    "The final image shows the castle, the amulet sitting in its highest tower. The man sits in front of the house, and the people are no longer scared, but are praising him."
    play amb s_looping_whispers fadein 2.0 volume 0.5
    "Only, they are not people, or at least not the same ones they were before. Although they look nearly identical, you can tell something is wrong. Maybe it’s just the way the fire hits the paint, but their skin looks almost sickly green."
    "Their smiles are too wide, stretched across their faces, yet the skin of their faces droops, as if they were wearing the mask of a person."
    "A million questions rush through your head. The castle is certainly hundreds of years old, and the mural looks ancient, yet it depicts the same man you had seen in the portrait of the house."
    play sound s_soft_thud
    show rain with Dissolve(1.5)
    play amb2 s_looping_rain_thunder fadein 1.5 volume 0.8
    "Your thoughts are quickly silenced once the first drop of cold rain hits your skin."
    hide glow_fire with Dissolve(1.5)
    scene bg castle_exterior_wall_path at slow_push with Dissolve(1.5)
    show rain
    show fog
    "The fire is extinguished, and the mural is obscured by the darkness. You no longer have a coat or pants, yet hypothermia is the least of your worries."
    play sound s_wolf_howl_1
    "You hear the howl of the wolves, though they might not get you before the plants do, now revitalized by the rain."
    stop amb fadeout 1.0
    scene bg castle_exterior_forest_edge at run_cam with Dissolve(1.0)
    show rain
    show fog
    "So, you make haste, heading back into the forest."
    show red_glow with Dissolve(0.8)
    play sound s_dark_magic_glimmer_sound
    "Just as you reach the edge, you dare to turn around, and you see a faint red glimmer coming from the castle."
    hide red_glow with Dissolve(1.0)
    play sound s_wolf_howl_3 volume 0.6
    "Wasting no more time, you head back into the forest."
    hide fog
    scene bg night_forest at run_cam with Dissolve(1.5)
    show rain
    play amb s_looping_whispers fadein 2.0 volume 0.5
    "You feel as if you are being watched. Every sound, every snapping branch, deeply unsettles you."
    with hpunch
    "You see faces in the trees, human-like figures in the distance that disappear when you squint your eyes. You think you need to sit down."
    scene bg cabin_exterior at slow_push with Dissolve(2.0)
    show rain
    show fog
    "After a few more minutes of wandering, you think you see a structure in the distance. You rub your eyes, but this one doesn’t go away."
    play sound s_soft_thud volume 0.5
    "You run towards it. Did you finally find the village? To your dismay, it is nothing but a lone cabin, seemingly abandoned. Adrenaline drained from your body, you now feel the full effects of your previous encounter. Your legs ache, your head pounds, and your arms are covered in burns."
    "Maybe the cabin will provide a safe place for some much needed rest."
    menu:
        "Do you continue or rest in the cabin?"
        "Continue":
            jump p8
        "Rest in the cabin":
            jump p11

label p6:
    stop amb fadeout 0.5
    stop amb2 fadeout 0.5
    hide fog
    scene bg castle_parlor with Dissolve(1.0)
    play music m_catacombs fadein 1.0 volume 0.8
    play amb s_fireplace_loop fadein 1.0 volume 0.6
    play amb2 s_looping_heartbeat fadein 2.0 volume 0.5
    show dust
    "You quickly extinguish your candle and behind an old table, your body concealed underneath the dust cloth."
    play sound s_soft_thud volume 0.6
    "From the gap between the cloth and the floor, you can make out heavy, black work boots entering the doorway. As he passes by, you dare to lift the cloth higher."
    show marshal west at walk_across(1.15, -0.15, 6.0) with Dissolve(0.3)
    "The man who resides in the house is the man from the portrait."
    hide marshal with Dissolve(0.4)
    "More shockingly, the portrait was smaller than the man. Before he turns around you duck behind the couch."
    show marshal northwest at spot(0.55, 0.9, 1.15), breathe with Dissolve(0.8)
    "Peeking around the corner, you can see him surveying the room, no amulet around his neck."
    show marshal northeast at spot(0.5, 0.9, 1.15), breathe with Dissolve(0.8)
    "You’re almost certain he heard your entrance."
    show marshal northwest at spot(0.35, 0.9, 1.2), breathe with Dissolve(0.6)
    "As he approaches your old hiding spot, you move around the side of the couch."
    play sound s_hard_thud
    with vpunch
    "He flips the old table with a single arm easily."
    scene bg castle_parlor_collapsed_entry with Dissolve(0.3)
    show dust
    show marshal northwest at spot(0.35, 0.9, 1.2), breathe
    play sound s_soft_thud volume 0.8
    "The thud nearly makes you gasp, and it collapses the rocks that once formed your entryway and escape route."
    show marshal northeast at spot(0.45, 0.9, 1.2), breathe with Dissolve(0.5)
    "He once again looks around the room attentively, a lion waiting for its prey to make a mistake before striking."
    play amb2 s_slow_cinematic_clock_ticking_loop volume 0.5
    "You hold your breath for what feels like an eternity."
    stop amb2
    show marshal east at walk_across(0.3, 0.8, 5.0)
    "The man moves across the room again, no floorboard making a sound beneath his feet."
    show marshal west at spot(0.8, 0.9, 1.2), breathe
    "This time, he grabs a small metal item from the top of the portrait."
    show marshal east at walk_across(0.8, 0.3, 0.5, 0.9, 1.2)
    "In one long, light step, the man was at the fireplace."
    play sound s_whooshy_catch_on_fire_sound volume 0.7
    show glow_fire with Dissolve(0.6)
    "He bent down and put the metal item, no, he put his entire hand in the fire."
    play amb2 s_looped_oozing_squelching fadein 1.0 volume 0.8
    "After the flesh of his hand had begun to liquidate, so that it was more goopy stump than a usable appendage, he calmly turned his attention to the painting."
    show marshal east at spot(0.3, 0.9, 1.2), breathe
    "Disgustingly, masterfully, he dragged his pink, charred, melted brush across the portrait, each stroke bringing the painting to life by his own hand."
    with hpunch
    "You have seen some terrible, unforgettable things throughout your life, but this one made you nearly throw up."
    stop amb2 fadeout 0.8
    hide glow_fire with Dissolve(1.0)
    show marshal east at walk_across(0.3, -0.2, 3.0, 0.9, 1.2)
    "Eventually, the squelching sound of flesh hitting canvas ceased, and the man left the room without a sound, without even stirring up dust."
    hide marshal with Dissolve(0.5)
    "Once you heard him go down the hall, you crept towards the fire, prodding it to see what he had put inside. You found a key, or at least, what was left of one."
    show glow_fire with Dissolve(0.6)
    "Although the blade was mangled, the metal melted together, you can make out a picture of the amulet on its handle."
    hide glow_fire with Dissolve(0.6)
    "Clever, you thought. Even though he couldn’t find you, he destroyed the key, likely to protect the amulet. Your escape route is blocked off, and you feel strangely compelled to pursue the amulet. What is so important about it that he would go to these lengths to keep it for himself?"
    "Now, the only question is how to get it."
    menu:
        "Do you follow him down the hall to try and gain more information or go upstairs to the room he came from?"
        "Follow him down the hall to try and gain more information":
            jump p13
        "Go upstairs to the room he came from":
            jump p14

label p8:
    stop amb fadeout 1.0
    stop amb2 fadeout 1.0
    hide fog
    scene bg cabin_exterior with Dissolve(0.5)
    show rain
    show fog
    play amb2 s_looping_rain_thunder volume 0.6
    "No time to stop now. After all this time, would you risk your freedom for a little rest and relaxation? You’ve been in tougher situations than this, and have always managed to come out on top, or at least alive. You rip off a suitable walking stick from a nearby tree and carry on past the cabin."
    scene bg cabin_exterior_lit_window with Dissolve(1.0)
    show rain
    show fog
    play sound s_soft_thud volume 0.4
    "As you pass it, you see a light turn on, the silhouette of a haggard woman shining through the curtains. Better to not deal with that, you think."
    scene bg night_forest at run_cam with Dissolve(1.2)
    show rain
    play amb s_looping_whispers fadein 1.0 volume 0.5
    "Although you feel as if you are being watched more than ever, your resolve is strong, and you feel your pace increase as you charge towards where the village should be, charging towards your freedom."
    hide rain
    stop amb fadeout 1.5
    stop amb2 fadeout 1.5
    scene bg village_outskirts at slow_push with Dissolve(2.0)
    show fog
    play amb s_loopable_crowd_background_sound fadein 3.0 volume 0.3
    play music m_catacombs volume 0.5
    "Soon enough, you see a warm light on the horizon. You have finally made it to the village."
    play sound s_wolf_howl_1 volume 0.3
    "As you reach the outskirts of town, you look back and see your stalkers fade into the darkness,"
    show merchant south at spot(0.72, 0.88, 1.15), breathe with dissolve
    "A merchant welcomes you into town. “Ova ‘ere, stranger!” The merchant says with a toothless grin. “Not wearin’ much, are ya? We’ll have to fix that before the celebration. You’ve come at a great time!”"
    hide fog
    scene bg merchants_home with Dissolve(1.0)
    show merchant southeast at spot(0.68, 0.9, 1.2), breathe with dissolve
    play amb s_fireplace_loop fadein 1.0 volume 0.4
    "He invites you into his home and gives you some spare clothes. “Where ya comin’ from?” he inquires, but you silently shake your head no. “Not much of a talker, are ya?"
    play sound s_coins_jinglinh_loop volume 0.6
    "Never mind that, our little town supports anyone in need of a fresh start, provided they can support us with a few pesetas.”"
    play sound s_coins_dropping_into_wooden_box
    "He winks and playfully elbows you. He’s a little strange, but you can tell he is a good man."
    show merchant south at spot(0.68, 0.9, 1.2), breathe
    "“Well, look at you, mate! You’re dressed perfectly for the ceremony."
    show merchant west at walk_across(0.68, 0.2, 2.5, 0.9, 1.2)
    "Follow me, and I’ll getcha introduced to the village elder.”"
    hide merchant
    stop amb fadeout 0.5
    scene bg village_street at slow_push with Dissolve(1.5)
    play amb s_loopable_crowd_background_sound fadein 1.0 volume 0.6
    show merchant east at walk_across(0.15, 0.4, 5.0, 0.92, 1.1)
    "As you follow him deeper into town, you are flanked on both sides by a mass of townsfolk, and you hear murmurs that you are going to a church of some kind."
    hide merchant
    scene bg cathedral_exterior at slow_push with Dissolve(1.5)
    play amb2 s_looping_creepy_church_bell fadein 2.0 volume 0.5
    "Fighting your way to stay by the merchant’s side, you eventually end up standing before a massive cathedral."
    play music m_catacombs volume 0.6
    "You hesitate for a moment after admiring the stained glass windows."
    play sound s_dark_magic_glimmer_sound volume 0.4
    "Just like the mural, they depict a group praising the eye amulet. Unlike the mural, however, the man in the black coat is nowhere to be seen. Although this revelation unsettles you, you decide to continue walking with the merchant rather than running away."
    "If these people were truly hostile to you, there would be no chance of escaping an entire mob of them at this point anyway."
    stop amb fadeout 1.5
    scene bg cathedral_interior at slow_push with Dissolve(1.5)
    show elder south at spot(0.56, 0.62, 0.55), breathe with dissolve
    show merchant northeast at spot(0.3, 0.95, 1.1), breathe with dissolve
    "Entering the church, you see an incredibly old woman at the lectern. Despite her advanced age, she still had an air of elegance."
    show elder south at spot(0.58, 0.7, 0.75), breathe
    "“That’s our leader,” the merchant whispers to you as you make your way down the aisle."
    show elder south at spot(0.7, 0.92, 1.1), breathe
    show merchant southeast at spot(0.25, 0.95, 1.15), breathe
    "“Ello my lady!” The merchant says with a courteous bow. “This ‘ere is the fresh meat. I just wanted to introduce him before the ceremony begins.”"
    hide merchant with dissolve
    "The woman waves off the merchant, who silently takes a seat in the front pews. She scans you closely, with calculating, prying eyes. “Where have you come from?” she inquisition, a subtle resentment in her voice. You give her a defiant look in retaliation."
    show elder southwest at spot(0.72, 0.92, 1.1), breathe
    with vpunch
    "Suddenly, she reels backwards in shock."
    show elder south at spot(0.4, 0.95, 1.15), breathe
    "“Come over here!” she quietly demands, leading you into a back corner of the church."
    play sound s_dark_magic_glimmer_sound
    show red_glow with Dissolve(0.5)
    "“You have seen the amulet! I saw its red glimmer reflected in your eyes.”"
    hide red_glow with Dissolve(1.0)
    show elder south at spot(0.5, 1.0, 1.35), breathe with Dissolve(1.0)
    "She continues, “Long ago, when I was a little girl, our people possessed a powerful enchanted element that brought our town great prosperity. We were led by my father, a great man who had only ever used the amulet’s power for the good of our people."
    show marshal south at spot(0.15, 0.95, 1.0), memory with Dissolve(1.5)
    "My father had a second in command, a Marshal who dealt with doling out the punishments that my father was too idealistic to stomach. Unlike my father, the marshal was a cruel man, and one that desired power above all else."
    show red_glow with Dissolve(1.0)
    "The amulet’s power corrupted him, and soon it began calling to him. Although it was invisible to everyone else, I could see it in his eyes. At that time, I was too young and foolish to realize the dangers of his desperation."
    hide marshal with Dissolve(1.0)
    "My pacifist father was choked to death in front of me while I lay there sobbing."
    show marshal southwest at spot(0.15, 0.95, 1.0), memory with Dissolve(1.0)
    "The Marshal took the amulet, and it granted him his deepest desires."
    show hollow south at spot(0.82, 0.95, 0.8), memory with Dissolve(1.0)
    show hollow southwest at spot(0.92, 0.95, 0.7), memory with Dissolve(1.0)
    play amb2 s_looping_whispers fadein 1.0 volume 0.4
    "What I saw was him using its powers to turn 30 of my father’s devoted followers into his personal cult. The extent of his powers, I don’t know."
    hide hollow with Dissolve(1.0)
    hide marshal with Dissolve(1.0)
    hide red_glow with Dissolve(1.0)
    "They marched out of town into the forest, and anyone who dared try and stop him was quickly dispatched.”"
    show elder south at spot(0.5, 1.0, 1.35), breathe
    "“I was powerless to do anything about it then, but this time, things will be different. Forgive me.”"
    show elder south at spot(0.5, 1.2, 2.0) with Dissolve(0.8)
    "The elder grabbed your head, pulling it close so that the bridges of your noses touched."
    play music m_catacombs volume 0.2
    play amb2 s_dark_choir_chants fadein 0.5 volume 0.9
    "“For as long as you live, you will not leave this place!”"
    show glow_blue
    with flash_w
    play sound s_dark_magic_glimmer_sound
    "Her eyes were a glowing blue as she recited these words, words which echoed in your skull and pierced your skull."
    with vpunch
    hide glow_blue with Dissolve(1.0)
    show elder south at spot(0.5, 0.95, 1.35), breathe
    "You dropped to the floor in the fetal position, head ringing and eyes bulging."
    play sound s_magical_spell_echo volume 0.6
    "“Enjoy the celebration,” she said, walking back to the lectern."
    show elder southwest at spot(0.8, 0.95, 1.2), breathe
    "“You’re going to get really familiar with this town,” she muttered."
    show glow_fire with Dissolve(0.6)
    "“Who’s ready to celebrate the amulet’s gifts!”"
    call ending("end_trapped", "TRAPPED ENDING")
    return

label p11:
    stop amb2 fadeout 0.5
    hide fog
    show fog
    "It would be foolish to continue your journey in your current state. Tired and injured, you might meander around the forest all night and never find the village, at least not before something else finds you."
    "So, you decide to hunker down in the cabin, resting and tending to your wounds for as long as your paranoia will allow."
    play amb2 s_looped_water_drip fadein 1.0 volume 0.7
    "As you approach the weathered steps, you smell dew, and you warped, wet wood chills you. On the steps, the fresh, cold air is replaced with the stink of rotting wood. It reminds you of that room in the castle."
    play sound s_soft_thud
    "You push the old door open, letting out a painful-sounding creak as its damp, spongy texture squishes under your hand."
    hide rain
    hide fog
    stop amb fadeout 0.5
    scene bg cabin_interior at slow_push with Dissolve(1.5)
    play amb s_looping_whispers fadein 2.0 volume 0.3
    "As you step inside, you notice the smell of rot has become even stronger. Still, it's better to be disgusted than dead. The moonlight peeks through the door behind you, and is reflected on a small glass bulb: an oil lamp. Thankfully, matches sit beside it on the corner table."
    "Something has finally gone your way today."
    show glow_lamp with Dissolve(1.0)
    "Lighting the lamp, you notice that there is something else on the table, an old journal."
    show journal_dim with Dissolve(0.8)
    "Curious, you begin reading. It takes all your strength just to separate the wet, mold-covered pages from each other. Most of the pages are destroyed, completely unreadable after years of wear. Whoever lived in this cabin has been gone a long time."
    play sound s_soft_thud volume 0.3
    journal "“We have been led by a false prophet, but He has freed us. His eyes, blazing and kind, showed me the beautiful truth. The true power of the amulet is only for the enlightened.”"
    journal "“I felt finally free, free to leave the shell that had confined me my whole life, that I never knew I wanted to leave before the Marshal showed me his plans for a new world. It’s time for me to undergo a metamorphosis.”"
    journal "“A hiker came to my cabin the other day, looking for the village. Such a shame it’s protected by magic, there are so many suitable hosts there. I asked for his name, just as He instructed, and offered him a stew dosed with a sleeping elixir."
    journal "The fool, who called himself Larry, was so hungry that he slurped it up without a thought."
    play sound s_magical_spell_echo volume 0.5
    journal "I then said these words: ‘Larry, corpus tuum est puparium meum.’ The power of the amulet made him pure."
    journal "Carefully, I began the procedure, just the way the Marshal showed me in the glorious dream hidden within his fierce eyes. First, just my foot."
    play amb2 s_looped_oozing_squelching fadein 1.0 volume 0.6
    journal "Even though he was hollow, I still felt the squelching, the constriction of his throat. Why did he still resist? The unenlightened need to learn to accept our gift. With great difficulty, the next foot."
    play sound s_gurgling_churning_sound volume 0.5
    journal "He began to convulse, and I moved faster. Soon enough, the waist, then my right arm, then the left. His legs became my legs, his arms, my arms. Finally, I fit his face over mine. The struggle loosened his skin. Still, he will make a suitable cocoon."
    journal "I could taste his thoughts, so many crude emotions. He should feel joy, to finally be a part of something larger. I-”"
    stop amb2
    hide journal_dim with Dissolve(0.5)
    play sound s_hard_thud
    with vpunch
    "Before you can continue reading, you hear a thud from the room behind you."
    show hollow southwest at approach(0.5, 1.1) with Dissolve(0.4)
    play sound s_long_monster_growl
    "You turn around, and are faced with a man- no, it was certainly no man."
    play amb2 s_looped_oozing_squelching fadein 1.0 volume 0.6
    "The creature was short, with a stooped back. It moved clumsily, like it was wading through water. It wore the skin of a man, draped loosely across its skinny body, hanging off its bones like a wet towel."
    show red_glow with Dissolve(1.0)
    "Its hollow, sunken eyes were nearly completely dark, besides a bright red glow emanating from somewhere deep inside its cavernous eye sockets."
    show hollow west at walk_across(0.55, 0.2, 1.8, 0.95, 1.15)
    "Taking advantage of your brief shock, it walks between you and the door."
    "No way out of this one."
    hide red_glow
    hide glow_lamp
    play sound s_glass_breaking
    show glow_fire with flash_w
    play amb2 s_intense_fire_burning_loop fadein 0.5 volume 1.0
    "You smash the oil lamp on its head, thinking that the monster might retreat the same way the plants did."
    play sound s_double_monster_shriek
    show hollow south at spot(0.4, 1.05, 1.5) with vpunch
    "Instead, it lets out a curdling roar."
    show dust
    "Dust spouts from its old vocal cords, staining your face."
    play amb s_looped_oozing_squelching volume 0.9
    "The monster grabs you, smothering you in its skin as it burns, cooking you in an oven of flesh. You melt into the beast as the house burns, collapsing around you. In your final moments, you see the same future the monster saw. You only have one purpose now. Evolve."
    call ending("end_monster", "MONSTER ENDING")
    return

label p13:
    stop amb fadeout 0.5
    stop amb2 fadeout 0.5
    hide dust
    hide glow_fire
    play sound s_soft_thud volume 0.5
    "You decided that the potential information he might lead you to outweighs the risk of getting caught."
    scene bg castle_hallway at slow_push with Dissolve(1.2)
    play amb2 s_looping_chains_dragging volume 0.25
    "Creeping out the door, you make your way down the hallway you heard the man walk through. At the end of it is a large door, slightly ajar."
    scene bg workshop at slow_push with Dissolve(1.5)
    play amb s_slow_cinematic_clock_ticking_loop volume 0.5
    "You slip your way inside, looking across the room. It was a very long room, with the walls covered with hunting tools, bear traps, and the pelts of animals. In the middle of the room were rows of tables covered in half-finished blueprints and metal scraps."
    "The room looked like a dungeon, but reminded you of a shop class you took in school as a child."
    show marshal north at spot(0.5, 0.64, 0.42) with Dissolve(1.0)
    "At the far end of the room was the man, looming over a toolbench. You crept row by row towards the man, trying to get a glimpse of what he was working on. You thought he was preparing a bear hide, but you couldn’t be sure yet. It’d be impossible to get any closer without him hearing you."
    play sound s_heavy_metal_object_falling
    "So, you carefully grab a piece of metal from the table you are hiding behind and fling it across the room."
    play sound s_hard_thud
    "It hits the door with a thud, which begins to creak."
    hide marshal
    show marshal east at dash_across
    play sound s_smooth_cold_wind_looped
    "The man moves with a speed you thought impossible for someone his size, even rivaling the wolves that drove you into this castle in the first place. Most impressively, the only sound you hear is the rushing of wind as he passes you. There's no time to waste."
    scene bg workshop at bench_push with Dissolve(1.0)
    "As you swiftly sneak to the man’s workbench, you realize he wasn’t preparing a bear at all, but the skin of a man. Your sickness returns as you stand up, leaning yourself against his desk to prevent stumbling from nausea."
    show blueprint at truecenter with Dissolve(0.8)
    "As you look down at the wretched blob of skin, you notice a blueprint peeking out from the corner. It was a model of the key that the man had melted in the fire. The keyblade had 3 spaces, with the third one shorter than the other two."
    play sound s_heavy_metal_object_falling
    "You try to reveal the blueprint further, knocking over one of the man’s tools in your haste."
    hide blueprint with Dissolve(0.2)
    show marshal south at spot(0.5, 1.15, 1.7), loom with dissolve
    play sound s_smooth_cold_wind_looped
    with vpunch
    "In an instant, you feel the chill of the wind hitting your back as you are lifted into the air neck first."
    show red_glow with Dissolve(0.8)
    "Choking you, he turns you to face him."
    play sound s_hard_thud
    with flash_r
    "The last thing you see is his hateful, piercing red eyes as he snaps your neck. Soon enough, your lifeless body will be on that table, too."
    call ending("end_masterpiece", "MASTERPIECE ENDING")
    return

label p14:
    stop amb fadeout 0.5
    stop amb2 fadeout 0.5
    hide dust
    hide glow_fire
    hide marshal
    hide red_glow
    play sound s_soft_thud volume 0.5
    "It would be certain demise trying to follow the man."
    play sound s_soft_thud volume 0.4
    "Instead of going down the dark hallway, you go up the stairs to investigate where he came from."
    scene bg grand_staircase at slow_push with Dissolve(1.2)
    play amb s_looped_water_drip volume 0.4
    "The staircase was grand and spiraling. Had its carpet not stenched of mildew, it might actually have been quite nice. You finally made your way to the top of the staircase. Your legs ached, but you did not dare to slow down or make a sound."
    scene bg marshals_bedroom at slow_push with Dissolve(1.5)
    play amb s_looping_chains_dragging fadein 1.0 volume 0.4
    "At the top was a single, huge bedroom, though it looked more like a torture chamber. You silently snuck around the chains hanging from the ceiling, being sure not to rattle them. On your right, you notice a humongous, padded, structure, a mix between a bed and a coffin."
    show red_glow with Dissolve(1.0)
    "Your attention is directed to the small glass pedestal, locked away at the far end of the room."
    play sound s_dark_magic_glimmer_sound
    "Inside, red gemstone shone in a beautiful glow. It was the amulet."
    play amb2 s_looping_heartbeat fadein 1.0 volume 0.8
    "You feel yourself being entranced by its divine power, your focus lasered in on the artifact."
    play sound s_soft_thud
    "You grab the end of a chain from the roof and attempt to smash the glass. It doesn’t matter if he heard you, all that mattered was the amulet."
    play sound s_hard_thud
    with flash_r
    with vpunch
    "The glass doesn’t smash, but instead reflects the damage, sending you reeling."
    play amb s_looping_chains_dragging volume 0.9
    "As you recover your senses, you hear the rattling of chains approaching."
    show marshal south at spot(0.5, 0.95, 1.2), breathe with Dissolve(0.8)
    "The man is in the room now."
    show marshal south at spot(0.5, 1.15, 1.7), loom with dissolve
    "He looms over you, sneering as he picks you up by the leg."
    show red_glow
    "You see the amulet in his eyes, calling you, guiding you."
    $ renpy.config.skipping = None
    $ command = renpy.input("You command:", length=80)
    $ spoken = re.sub(r"[^a-z ]", " ", command.lower())
    $ spoken = " ".join(spoken.split())
    if "marshal" in spoken and "corpus tuum est puparium meum" in spoken:
        jump p15
    else:
        jump p17

label p15:
    play sound s_magical_spell_echo
    show red_glow
    with flash_r
    "“Marshal! Corpus tuum est puparium meum!”"
    show marshal west at stagger
    with vpunch
    "In agony, the man backpedals, clutching his heart as he clumsily crashes into the bed."
    play amb s_looping_chains_dragging volume 1.0
    "You dash towards the amulet as he follows close behind with footsteps like drums, enraged by your defiance."
    play sound s_heavy_metal_object_falling
    "As he follows, the chains drag and wrap around his body, his lack of composure spelling out his demise, entangled in a metal tomb of his own making."
    play sound s_magical_spell_echo
    hide marshal with Dissolve(4.0)
    "You repeat the phrase again and again, watching his muscles shrink, then his eyes, and finally his bones until he was nothing more than a loose pile of skin."
    play sound s_double_monster_shriek
    play amb2 s_looping_zombie_sound fadein 1.0 volume 0.8
    stop amb fadeout 1.0
    "Outside, you hear a shrieking."
    play sound s_wolf_howl_3 volume 0.5
    with hpunch
    "A horde of monsters emerges from the forest, loose skin dragging behind them like capes. They are mindless, grunting and tripping over their own stolen flesh, but they have one sole purpose: Gain vengeance for their fallen master."
    play amb2 s_looped_oozing_squelching volume 0.8
    "At this rate, you won’t have time to find a key for the amulet and leave before they make it inside the room."
    play sound s_dark_magic_glimmer_sound
    with flash_r
    "Once again, you are struck by a vision, searing into your mind like a branding iron on skin. The man’s hand is still hot, warm enough to mold into the shape of a key."
    $ renpy.config.skipping = None
    $ key_order = ["a", "b", "c", "d"]
    $ renpy.random.shuffle(key_order)
    $ shape = renpy.call_screen("key_choice", "You call upon the amulet, requesting it show you the shape needed to free it.", key_order)
    if shape == "a":
        jump p16
    else:
        jump p18

label p16:
    stop amb2 fadeout 0.5
    play sound s_gurgling_churning_sound
    "With all your might, you drag the Marshal's huge body across the floor. Painstakingly, the mold his warm, liquidy pink stump into the shape of the key."
    with vpunch
    "The process burns your hand beyond repair, but that doesn’t matter; you won’t need them soon enough."
    play sound s_dark_magic_glimmer_sound
    "The key works, and you force the glass box open with shaky hands."
    play music m_catacombs volume 0.3
    show glow_fire
    with flash_w
    "The amulet shines brighter than the sun as you slip it on."
    play amb s_looping_whispers fadein 1.0 volume 0.9
    "It whispers to you: “The heretics will refuse to listen… take my power and unleash your deepest desires, and they will kneel before you.” Immediately, you knew what you must do."
    play amb2 s_dark_choir_chants fadein 2.0 volume 0.8
    "All you’ve ever wanted is to be free from those who want to imprison you, who want to control you. It’s time that you are in control."
    play sound s_evil_demonic_laugh volume 0.5
    "But the imbeciles won’t listen to you. You need to evolve."
    play sound s_hard_thud
    show hollow south at spot(0.2, 0.98, 1.0), breathe with dissolve
    show hollow southeast at spot(0.8, 0.98, 1.0), breathe with dissolve
    with vpunch
    "You crawl into the loose skin of the Marshal, draping it across your body like a cloak as his army breaks down the door."
    show hollow southwest at spot(0.5, 0.98, 1.1), breathe with dissolve
    "They are no longer monsters to you."
    show glow_fire
    "They are beautiful, they are the enlightened. With them, you could control the entire world."
    call ending("end_marshal", "The Marshal Ending")
    return

label p17:
    stop amb fadeout 0.3
    stop amb2 fadeout 0.3
    play sound s_evil_demonic_laugh
    "The man laughs."
    with vpunch
    "It is uproarious, like a volcano erupting. Your words had no effect on him. Could the amulet have deceived you? No, it would never. You just didn’t pay enough attention to the visions it showed you, visions of another life."
    play sound s_glass_breaking
    with flash_w
    "Your moment of reflection is cut short as the man hurls you out the window."
    call ending("end_silent", "SILENT ENDING")
    return

label p18:
    stop amb fadeout 0.5
    play amb2 s_looped_oozing_squelching volume 0.6
    "You mold the key the best you can, and navigate his deflated mass of a hand into the keyhole. You twist the blade, and… it doesn’t open. You try again, nothing."
    play sound s_soft_thud
    "You twist the other way. Doesn’t work."
    play sound s_looping_heartbeat volume 0.7
    "Could the amulet have deceived you? No, it would never. You just didn’t pay enough attention to the visions it showed you, visions of another life."
    show hollow south at spot(0.25, 1.0, 1.3) with dissolve
    show hollow southeast at spot(0.75, 1.0, 1.3) with dissolve
    play sound s_double_monster_shriek
    with hpunch
    "You begin laughing, resigning yourself to fate as the Marshal’s men jump on top of you, suffocating you, absorbing you into their gelatinous mass."
    call ending("end_anticlimactic", "ANTICLIMACTIC ENDING")
    return

label end_wolves:
    stop amb fadeout 0.2
    stop amb2 fadeout 0.2
    stop music fadeout 0.5
    play sound s_wolf_howl_1
    show red_glow
    with flash_r
    with hpunch
    call ending("end_wolves_img", "OUT OF TIME ENDING", "s_looping_wold_growling")
    return

label ending(img, title=None, snd=None):
    window hide
    hide screen card
    stop amb fadeout 1.0
    stop amb2 fadeout 1.0
    stop music fadeout 1.5
    hide dust
    hide fog
    hide rain
    hide glow_fire
    hide glow_lamp
    hide glow_blue
    hide red_glow
    hide marshal
    hide hollow
    hide elder
    hide merchant
    hide journal_dim
    hide blueprint
    if snd:
        $ renpy.sound.play(getattr(store.audio, snd))
    $ vig_on = False
    $ quick_menu = False
    scene black with Dissolve(0.6)
    scene expression img at ending_push with Dissolve(1.8)
    play music m_suspenseful fadein 3.0 volume 0.5
    if title:
        show screen ending_title(title)
    $ renpy.pause(4.0, hard=True)
    $ renpy.pause()
    hide screen ending_title
    scene black with Dissolve(1.5)
    return
