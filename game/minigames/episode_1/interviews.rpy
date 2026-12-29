define l = Character("Leonardo", image="leonardo", kind=bubble, color="#547b91")
define gi = Character("Giulia", image="giulia", kind=bubble, color="#a04d44")
define ga = Character("Gabriele", image="gabriele", kind=bubble, color="#547b91")

define EPISODE_01_REQUIRED_INTERVIEW_ANSWERS = {
    "leonardo": 0,
    "giulia": 1,
    "gabriele": 0,
}

init python:
    def episode_01_notepad_grid(width, height, spacing=40):
        layers = [
            (0, 0),
            Solid("#fffefb", xsize=width, ysize=height),
        ]

        for y in range(spacing, height, spacing):
            layers.extend(((0, y), Solid("#9797979f", xsize=width, ysize=1)))

        for x in range(spacing, width, spacing):
            layers.extend(((x, 0), Solid("#9797979f", xsize=1, ysize=height)))

        return Composite((width, height), *layers)

    INTERVIEW_QUESTION_GRID = episode_01_notepad_grid(1000, 600)

default episode_01_interviews_done = []
default episode_01_interviews_finished = False
default episode_01_interview_answers = {}

label episode_01_interviews:

    $ episode_01_interviews_done = []
    $ episode_01_interviews_finished = False
    $ episode_01_interview_answers = {}

    while not episode_01_interviews_finished:
        scene bg interrogation

        while not episode_01_interviews_finished:
            window hide
            call screen episode_01_interview_roster(episode_01_interviews_done)
            window auto

            if _return == "leonardo":
                call interview_leonardo
                $ episode_01_interviews_done.append("leonardo")
            elif _return == "giulia":
                call interview_giulia
                $ episode_01_interviews_done.append("giulia")
            elif _return == "gabriele":
                call interview_gabriele
                $ episode_01_interviews_done.append("gabriele")
            if len(episode_01_interviews_done) == 3:
                $ episode_01_interviews_finished = True

            scene bg interrogation

        window hide
        call screen episode_01_interview_notepad(episode_01_interview_answers)
        window auto

        if _return != "ready":
            $ episode_01_interviews_done = [witness for witness, answer in EPISODE_01_REQUIRED_INTERVIEW_ANSWERS.items() if episode_01_interview_answers.get(witness) == answer]
            $ episode_01_interviews_finished = False

    scene bg bullpen
    show amy at left

    return

label interview_leonardo:

    scene bg interrogation
    show amy at left
    show leonardo neutral at center

    a "Thanks for coming in, Leonardo. Before we get started, can you tell us a little about yourself?"

    hide amy
    show leonardo worried at center

    l "Ah, well, I work as a delivery rider for DeliverU. I mean, this wasn't what I always did, but I needed a job after my daughter got sick recently."

    show amy at left

    a "What were you doing before you were a delivery rider?"

    hide amy
    show leonardo smile at center

    l "I'm a clerk. I mean, well, I {i}was{/i} one. I retired a while ago. My daughter is an engineer, but she fell sick recently, so I picked up the odd job again so I could help her out."

    show amy at left

    a "So what exactly went wrong?"

    hide amy
    show leonardo smile at center

    l "It was great when I first signed up; I was getting gigs regularly, and I would constantly check the {b}numbers{/b} to make sure they were high."

    l "I thought it allowed me to be really {b}flexible{/b} since I could be there for my daughter whenever she needed me."

    show leonardo sad at center

    l "But, my daughter's condition started worsening. I needed to take her to the hospital more often, sometimes we'd have to stay the night."

    show leonardo neutral at center
    
    l "I still tried to go into work whenever I had a bit of free time, but the app wasn't being so generous with me anymore."

    l "I didn't know what was wrong. I started logging into the app more often, I tried staying on it longer too. I started keeping the app open and watching it, hoping I'd be assigned a delivery, but many days, I'd only get one."

    l "I just didn't know what to do."
    
    window hide
    call screen episode_01_interview_questions([
        "Did you state the reasons why you were unable to show up more often?",
        "You mentioned a number, can you tell me more about it?",
        "Do you feel like the company, DeliverU, has done you wrong?",
    ])
    window auto

    $ episode_01_interview_answers["leonardo"] = _return

    if _return == 0:
        show leonardo sad
        l "No, I couldn't do that... there was nowhere I could record that info. If you missed a shift, that was just it."
    elif _return == 1:
        show leonardo smile
        l "Oh, ahh..."
        l "I don't know much about what the number meant. It was a {b}score{/b}. There wasn't a lot to go on for me."
    elif _return == 2:
        show leonardo smile
        l "I mean, I did miss a couple shifts there..."
        show leonardo neutral
        l "But I still felt very blindsided, I really was banking on the app for a while there."

    hide leonardo
    hide amy
    return

label interview_giulia:

    scene bg interrogation
    show amy at left
    show giulia neutral at center

    a "Thanks for meeting with us, Giulia. You're here as DeliverU's spokesperson, yes?"

    hide amy
    show giulia smile at center
    
    gi "Yes, thanks for having me, Detective. I'm here on DeliverU's behalf, in light of the recent incidents."

    show amy at left
    
    a "Could you walk us through it?"

    hide amy
    show giulia upset at center
    
    gi "Of course! There have been some recent accusations against DeliverU, claiming that the app treated its delivery riders unfairly. I'm happy to clear up any misunderstandings!" 

    show amy at left

    a "What might have caused the delivery riders to claim that the app has been unfair towards them?"

    hide amy
    show giulia pensive at center

    gi "I do not want to talk about our delivery riders in a reductive manner, but..."

    show giulia upset at center

    gi "The {i}number of gigs{/i} the app assigns you depends on {i}how consistent{/i} you've been with your usage of the app."

    gi "There's no room for any human error or bias here, because its an automated process!"
    
    window hide
    call screen episode_01_interview_questions([
        "Are you claiming that its the delivery riders' fault for being discriminated against?",
        "How is the app calculating the consistency of a delivery rider?",
        "Has DeliverU offered any financial compensation or PR outreach to smooth things over?",
    ])
    window auto

    $ episode_01_interview_answers["giulia"] = _return

    if _return == 0:
        gi "No, that's not what I meant! But you also can't expect to keep being given rides when you keep missing shifts!"
        show giulia sad
        gi "The company needs to remain profitable, and we can't do that if we don't assign rides promptly and ensure their delivery is smooth."
    elif _return == 1:
        show giulia speak at center
        gi "The system assigns each rider a {b}reliability{/b} score. The higher the score, the higher the chances that the rider could be trusted to complete a delivery."
        show giulia smile at center
        gi "This is something we need to do, to maintain our competitive edge."
    elif _return == 2:
        show giulia smile at center
        gi "We've already issued a formal statement reaffirming our commitment to our valued partners and have launched a feedback survey."
        show giulia pensive at center
        gi "As for compensation, there's nothing to compensate for when the system is working entirely as intended."

    hide amy
    return

label interview_gabriele:

    scene bg interrogation
    show amy at left
    show gabriele angry at center

    a "Thanks for coming in, Gabriele. For the record, can you tell us how you're affiliated with DeliverU?"

    hide amy

    ga "Yeah, I guess. I'm the one who built the algorithm that DeliverU uses. I currently maintain it too."
    
    show amy at left

    a "Do you know why we've brought you in here today?"

    hide amy
    show gabriele defensive

    ga "I don't know what they're all complaining about. The algorithm is really accurate at ranking delivery riders based on their reliability scores. If they just followed the rules, they would've been ranked higher."

    show amy at left
    
    a "Could you tell us what those rules are?"

    hide amy
    show gabriele angry

    ga "They're really not that hard. Login early and be in position. Cancel atleast 24 hours prior. Just attend all your booked sessions. Work during peak demand hours."

    ga "That's all you have to do to stay in the priority list of riders."

    show amy at left

    a "Hmm. You are aware that such a cut-and-dry algorithm would mean that it {b}penalizes workers for legally protected reasons{/b}, right?"

    hide amy
    show gabriele angry

    ga "The algorithm is explainable, intepretable, verifiable. How favorable your outcome is simply depends on how consistent your input has been. I don't see what you mean."

    window hide
    call screen episode_01_interview_questions([
        "What specific data points does the algorithm use to calculate those scores?",
        "Did DeliverU management instruct you to filter out protected demographics?",
        "Does the system apply these exact same rules to every single rider?"
    ])
    window auto

    $ episode_01_interview_answers["gabriele"] = _return

    if _return == 0:
        ga "Just raw attendance logs—timestamps, cancellations, and missed shifts. We don't collect the reasons behind an absence; it's just a binary mark against their reliability."
    elif _return == 1:
        ga "Not at all. In fact, I deliberately stripped out all personal data like age, gender, and medical history so the code couldn't discriminate even if someone wanted it to."
    elif _return == 2:
        ga "Yes, 100 percent. There are no manual overrides or special favors from dispatchers. Everyone gets judged by the exact same math."

    hide amy
    return

screen episode_01_interview_questions(questions):
    modal True

    add Solid("#09131bdc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 600
        background Solid("#244e68")
        padding (8, 8)

        frame:
            xfill True
            yfill True
            background INTERVIEW_QUESTION_GRID
            padding (30, 24)

            vbox:
                spacing 12

                hbox:
                    xfill True

                    vbox:
                        spacing 2
                        text "Choose a question" size 32 bold True font "fonts/Kalam-Regular.ttf" color "#25343a" xalign 0.5

                frame:
                    xfill True
                    ysize 2
                    background Solid("#8d3026")

                vbox:
                    spacing 10

                    for index, question in enumerate(questions):
                        button:
                            style "interview_question_bubble_button"
                            action Return(index)

                            text question style "interview_question_text" yalign 0.5

screen episode_01_interview_notepad(answers):
    modal True

    $ leonardo_answer = answers.get("leonardo")
    $ giulia_answer = answers.get("giulia")
    $ gabriele_answer = answers.get("gabriele")
    $ has_worker_penalty = leonardo_answer == EPISODE_01_REQUIRED_INTERVIEW_ANSWERS["leonardo"]
    $ has_reliability_detail = giulia_answer == EPISODE_01_REQUIRED_INTERVIEW_ANSWERS["giulia"]
    $ has_algorithm_detail = gabriele_answer == EPISODE_01_REQUIRED_INTERVIEW_ANSWERS["gabriele"]
    $ has_enough_evidence = has_worker_penalty and has_reliability_detail and has_algorithm_detail

    add Solid("#09131bdc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1380
        ysize 540
        background Solid("#244e68")
        padding (14, 14)

        frame:
            xfill True
            yfill True
            background Solid("#fffefb")
            padding (36, 26)

            vbox:
                xfill True
                spacing 12

                hbox:
                    xfill True

                    vbox:
                        spacing 2
                        text "Amy's Case Notes" size 36 bold True color "#30251a"

                frame:
                    xfill True
                    ysize 2
                    background Solid("#8d3026")

                vbox:
                    xfill True
                    spacing 16

                    use episode_01_interview_evidence_row(
                        "LEONARDO  /  MISSED SHIFTS",
                        "Riders had no way to explain why they missed a shift.",
                        "Ask Leonardo whether riders could explain missed shifts.",
                        has_worker_penalty
                    )

                    use episode_01_interview_evidence_row(
                        "GIULIA  /  RELIABILITY SCORE",
                        "Reliability scores influenced how many gigs riders received.",
                        "Ask Giulia how the app calculates rider consistency.",
                        has_reliability_detail
                    )

                    use episode_01_interview_evidence_row(
                        "GABRIELE  /  ALGORITHM INPUTS",
                        "The system counted absences without recording their reasons.",
                        "Ask Gabriele what attendance data the algorithm used.",
                        has_algorithm_detail
                    )

                fixed:
                    xfill True
                    ysize 42

                    vbox:
                        xalign 0.0
                        yalign 0.5
                        spacing 3
                        text ("EVIDENCE COMPLETE" if has_enough_evidence else "EVIDENCE GAPS REMAIN") size 14 bold True color ("#2c6e49" if has_enough_evidence else "#8d3026")
                        text ("Ready to move on to the case review." if has_enough_evidence else "Re-interview only witnesses marked MISSING.") size 16 color "#604a2f"

                    if has_enough_evidence:
                        textbutton "PROCEED TO CASE" style "interview_notepad_button" action Return("ready") xalign 1.0 yalign 0.5
                    else:
                        textbutton "RE-INTERVIEW" style "interview_notepad_button" action Return("retry") xalign 1.0 yalign 0.5

screen episode_01_interview_evidence_row(heading, recorded_text, missing_text, found):
    vbox:
        xfill True
        spacing 5

        fixed:
            xfill True
            ysize 34
            text heading size 16 bold True color "#6d5638" yalign 0.5
            if found:
                add "images/episode_1/recorded_note.png" xalign 1.0 yalign 0.5
            else:
                add "images/episode_1/missing_note.png" xalign 1.0 yalign 0.5

        text (recorded_text if found else missing_text):
            font "fonts/Kalam-Regular.ttf"
            size 24
            color "#30251a"
            xfill True

        frame:
            xfill True
            ysize 1
            background Solid("#b8aa92")

screen episode_01_interview_roster(completed):
    modal True

    add Solid("#09131bc9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 710
        background Solid("#e8e1d2")
        padding (30, 24)

        vbox:
            spacing 16

            hbox:
                xfill True

                vbox:
                    spacing 3
                    text "INTERVIEW ROSTER" size 13 bold True color "#8d3026"
                    text "Who do you want to talk to?" size 32 bold True color "#25343a"
                    text "Select available witnesses; case notes open automatically afterward." size 16 color "#586267"

            hbox:
                xfill True
                spacing 16

                vbox:
                    xsize 300
                    ysize 500
                    spacing 8

                    if "leonardo" in completed:
                        textbutton "LEONARDO" style "interview_roster_done_button" action NullAction() sensitive False
                    else:
                        textbutton "LEONARDO" style "interview_roster_name_button" action Return("leonardo")

                    frame:
                        xfill True
                        yfill True
                        background Solid("#c4c0b5" if "leonardo" in completed else "#30434a")
                        padding (10, 10)

                        fixed:
                            xfill True
                            yfill True
                            add "leonardo neutral" zoom 0.62 xalign 0.5 yalign 0.5
                            if "leonardo" in completed:
                                add Solid("#858585aa")
                                text "INTERVIEW COMPLETE" size 16 bold True color "#ffffff" xalign 0.5 yalign 0.5

                    text "DELIVERY RIDER" size 14 bold True color "#715839" xalign 0.5

                vbox:
                    xsize 300
                    ysize 500
                    spacing 8

                    if "giulia" in completed:
                        textbutton "GIULIA" style "interview_roster_done_button" action NullAction() sensitive False
                    else:
                        textbutton "GIULIA" style "interview_roster_name_button" action Return("giulia")

                    frame:
                        xfill True
                        yfill True
                        background Solid("#c4c0b5" if "giulia" in completed else "#694650")
                        padding (10, 10)

                        fixed:
                            xfill True
                            yfill True
                            add "giulia sad" zoom 0.62 xalign 0.5 yalign 0.5
                            if "giulia" in completed:
                                add Solid("#858585aa")
                                text "INTERVIEW COMPLETE" size 16 bold True color "#ffffff" xalign 0.5 yalign 0.5

                    text "DELIVERU SPOKESPERSON" size 14 bold True color "#715839" xalign 0.5

                vbox:
                    xsize 300
                    ysize 500
                    spacing 8

                    if "gabriele" in completed:
                        textbutton "GABRIELE" style "interview_roster_done_button" action NullAction() sensitive False
                    else:
                        textbutton "GABRIELE" style "interview_roster_name_button" action Return("gabriele")

                    frame:
                        xfill True
                        yfill True
                        background Solid("#c4c0b5" if "gabriele" in completed else "#435849")
                        padding (10, 10)

                        fixed:
                            xfill True
                            yfill True
                            add "gabriele defensive" zoom 0.62 xalign 0.5 yalign 0.5
                            if "gabriele" in completed:
                                add Solid("#858585aa")
                                text "INTERVIEW COMPLETE" size 16 bold True color "#ffffff" xalign 0.5 yalign 0.5

                    text "DELIVERU DEVELOPER" size 14 bold True color "#715839" xalign 0.5

            fixed:
                xfill True
                ysize 24
                text "COMPLETED: [len(completed)] / 3":
                    size 16
                    bold True
                    color "#25343a"
                    xalign 0.5
                    yalign 0.5

style interview_roster_name_button is button:
    background Solid("#385b70")
    hover_background Solid("#4b7892")
    xfill True
    ysize 48
    padding (14, 8)

style interview_roster_name_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 18
    bold True
    xalign 0.5

style interview_roster_done_button is interview_roster_name_button:
    background Solid("#929087")
    hover_background Solid("#929087")

style interview_roster_done_button_text is interview_roster_name_button_text:
    color "#dedbd1"
    hover_color "#dedbd1"

style interview_question_bubble_button is button:
    xfill True
    ysize 100
    padding (18, 12)

style interview_question_text is text:
    color "#26353b"
    hover_color "#ff6060"
    font "fonts/Kalam-Regular.ttf"
    size 25
    xfill True

style interview_notepad_button is button:
    background Solid("#385b70")
    hover_background Solid("#4b7892")
    padding (18, 10)

style interview_notepad_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 16
    bold True
