define s = Character("Kunikuzushi")
define k = Character("Kazuha")
define n = Character(None, what_prefix="(", what_suffix=")")

image k1:
    "Images/char/kazuha.png"
    zoom 0.5

image s1:
    "Images/char/scara.png"
    zoom 1

image apartment-bed-bedroom-raining = "images/apartment-bed-bedroom-day.jpg"

init:
    transform shiver:
        linear 0.05 xoffset -5
        linear 0.05 xoffset 5
        repeat 5

init:
    transform jump:
        linear 0.1 yoffset -15
        linear 0.1 yoffset 0
        linear 0.05 yoffset -5
        linear 0.05 yoffset 0


label start:
    scene apartment-bed-bedroom-raining
    show s1 at right
    show k1 at left, jump
    k "What's that?"
    k "The hell you brought a dress?"
    menu: 
        "What? Didn't someone teach you about not peeking on someone suitcase?":
            jump choice1
        "It's for tomorrow dinner.":
            jump choice2
        "Not any of your business.":
            jump choice3

label choice1:
    show s1 at right, jump
    s "What? Didn't someone teach you about not peeking on someone suitcase?"
    show k1 at left, jump
    k "I'm not 'peeking', it's practically in front of me. What do you expect?"
    show s1 at right, jump
    s "You can close your eyes or something."
    show k1 at left, jump
    k "Well obviously i can't."
    show s1 at right, jump
    s "Why can't you? do you need me to make that eyes of yours close forever?"
    hide k1
    show k1 at left, shiver
    k "Ugh.. No need."
    k "'M just asking, why are you being so defensive?"
    k "Can you just tell me?"
    show s1 at right, jump
    s "Hmph."
    jump choice2

label choice2:
    show s1 at right, jump
    s "It's for tomorrow dinner."
    k "....?"
    show k1 at left, jump
    k "..What dinner?"
    s "...."
    show s1 at right, jump
    s "Seriously, Kazuha?"
    s "You don't even know your schedule?!" with hpunch
    s "How can you not remember that stupid schedule?!" with hpunch
    s "It was literally on the board a month before out trip started, and yet you still managed to forget it?!" with hpunch
    show k1 at left, jump
    k "Damn."
    k "I forgot my suit."
    show s1 at right, jump
    s "I CAN'T BELIEVE YOU FORGOT." with hpunch
    show s1 at right, jump
    s "Are you seriously forgot about that damn suit when you can memorize complex formulas?"
    s "I can't believe i stucked with a partner that can't even remember his own schedule."
    show k1 at left, jump
    k "Well you can't blame me for that??"
    show s1 at right, jump
    s "Well of course i blame you for that! You and your idiotic brain that can't even remember the point of this trip!!"
    s "...."
    s "Honestly, Kazuha... forgetting your suit the night before a formal dinner? Pathetic. I can give you suggestion."
    menu: 
        "Buy a new suit and pretend this never happened.":
            jump choice4
        "Rent one, like a normal person who plans ahead.":
            jump choice5
        "Show up tomorrow in your current clothes and watch me die of second-hand of embarassment.":
            jump choice6
        "Skip the dinner entirely.":
            jump choice7
    return

label choice3:
    show s1 at right, jump
    s "Not any of your business."
    show k1 at left, jump
    k "Seriously?"
    k "You're suspiciously defensive about that."
    k "Sure you're not going to any affair with that?"
    show s1 at right, jump
    s "...."
    s "Are you acussing me now?"
    jump choice2

label choice4:
    show s1 at right, jump
    s "Obviously, we're buying you a new suit. Did you think i'd let you walk in tomorrow wearing some rent-a-rag? please."
    show k1 at left, jump
    k "That was the one you suggest? are you trying to drain my wallet right on this oh to Paris trip?"
    show s1 at right, jump
    s "That was the one you concern about?"
    s "Conside it an invesment—in looking like you actually deserve to be seen by me."
    n "Kunikuzushi folded his arms, already imagining the tailored fit."
    show s1 at right, jump
    s "Besides, you can't put a price on diginity.. though in your case, it's going to cons at least a few hundred."
    n "Kazuha sighs, shaking his head, though his tone stays light."
    show k1 at left, jump
    k "And here i thought you were doing this out of kindness."
    show s1 at right, jump
    s "Kindness? don't flatter yourself. This is self-preservation."
    return

label choice5:
    show s1 at right, jump
    s "We'll rent you one. It's faster, cheaper, and at least i wont have to watch you pick something that looks like it came from a thrift bin in 1998."
    show k1 at left, jump
    k "Cheaper? That's suprisingly considerate of you."
    show s1 at right, jump 
    s "Don't get the wrong idea. i'm bot sparing your wallet—I just don't trust you to make permanent purcases unsupervised."
    s "Think of it as damage control."
    show k1 at left, jump
    k "You make  it sound like i'm a walking dissaster."
    show s1 at right, jump
    s "Not a disasster—the disasster. And you're lucky i'm here to keep you presentable."
    return

label choice6:
    show s1 at right, jump
    s "You know what? let's go with this one. Show up tomorrow exatly as you are now."
    n "Kunikuzushi tone drips with mock delight."
    s "I can already picture the whisper—and the priceless look on our classmate's face when they saw you."
    n "Kazuha lets out a dry laugh, clearly unimpressed"
    show k1 at left, jump
    k "So you want me to humiliate both of us?"
    show s1 at right, jump
    s "Oh, I'l be fine. I'll just tell everyone you're... an experimental art piece. Or maybe the tragic before-shot in a fashion magazine."
    s "Besides, watching the maître d’ try to decide whether to seat you or throw you out could be the only entertaining part of the night."
    show k1 at left, jump
    k "You really do take joy in my suffering, don't you?"
    return

label choice7:
    show s1 at right, jump
    s "Forget the suit. Forget the dinner."
    n "Kunikuzushi leans back in his chair, gazed fixed on the Eiffel Tower glittering through the hotel window."
    s "Why waste our night trapped in some pretentious baquet hall, listening to our classmates pretend they're royalty? We're in Paris. We could be anywhere else."
    show k1 at left, jump
    k "Skipping the collage formal dinner? That's... bold. And here i thought you'd drag me there just to make me suffer."
    show s1 at right, jump
    s "Oh, I stil plan to make you suffer—just in a ways that dom't involve lukewarm chicken and fake smiles."
    s "Come om, Kazuha. Paris at night, no schedule, np dress code. Tell me that's not a better use of our time."
    show k1 at left, jump
    k "You're dangerous when you sound this convincing."
    show s1 at right, jump
    s "Dangerous? No. Efficient. Now get your coat—we've got a city to steal."
    return
    