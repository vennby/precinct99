define CASEFILE_RESOURCES = (
    (
        "NEWS ARTICLE",
        "TechCrunch",
        "January 2021 report on the Bologna ruling against the rider-ranking algorithm.",
        "https://techcrunch.com/2021/01/04/italian-court-rules-against-discriminatory-deliveroo-rider-ranking-algorithm/",
    ),
    (
        "LEGAL ANALYSIS",
        "Italian Labour Law e-Journal",
        "Academic analysis of Frank, the shift-booking system, and discrimination law.",
        "https://doi.org/10.6092/issn.1561-8048/12990",
    ),
    (
        "EU AI ACT",
        "European Commission",
        "Official guide to risk-based rules, including worker-management AI.",
        "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai",
    ),
)

define CASEFILE_CONTENT_WIDTH = 1467
define CASEFILE_CARD_SPACING = 12
define CASEFILE_CARD_WIDTH = 481

screen deliveroo_casefile():
    modal True
    on "show" action SetVariable("quick_menu", False)
    on "hide" action SetVariable("quick_menu", True)

    add Solid("#11192399")

    fixed:
        xsize 1700
        ysize 960
        xalign 0.5
        yalign 0.5

        frame:
            xpos 45
            ypos 62
            xsize 1625
            ysize 875
            background Solid("#76502e")
            padding (0, 0)

        frame:
            xpos 130
            ypos 12
            xsize 500
            ysize 110
            background Solid("#c99a5c")
            padding (22, 12)

        frame:
            xpos 35
            ypos 52
            xsize 1630
            ysize 885
            background Solid("#b98143")
            padding (0, 0)

        frame:
            xpos 86
            ypos 98
            xsize 1535
            ysize 820
            background Solid("#775533")
            padding (0, 0)

        frame:
            xpos 80
            ypos 92
            xsize 1535
            ysize 820
            background Solid("#f3ead6")
            padding (0, 0)

            vbox:
                spacing 0
                xfill True

                frame:
                    xfill True
                    ysize 96
                    background Solid("#ece1cb")
                    padding (34, 14)

                    vbox:
                        spacing 3
                        text "INCIDENT CASE FILE" size 34 bold True color "#1f1812"
                        text "EPISODE 01  /  REAL CASE & AI SAFETY STUDY" size 16 bold True color "#4d3d2c"

                frame:
                    xfill True
                    yfill True
                    background Solid("#f3ead6")
                    padding (34, 14)

                    vbox:
                        spacing 12
                        xsize CASEFILE_CONTENT_WIDTH

                        hbox:
                            spacing 36
                            xsize CASEFILE_CONTENT_WIDTH

                            vbox:
                                spacing 2
                                text "ORGANIZATION" style "casefile_meta_label"
                                text "DELIVEROO ITALY" style "casefile_meta_value"

                            vbox:
                                spacing 2
                                text "LOCATION" style "casefile_meta_label"
                                text "BOLOGNA, ITALY" style "casefile_meta_value"

                            vbox:
                                spacing 2
                                text "SYSTEM" style "casefile_meta_label"
                                text "FRANK / SHIFT-BOOKING SYSTEM" style "casefile_meta_value"

                            vbox:
                                spacing 2
                                text "COURT ORDER" style "casefile_meta_label"
                                text "31 DEC 2020" style "casefile_meta_value"

                        frame:
                            xsize CASEFILE_CONTENT_WIDTH
                            ysize 2
                            background Solid("#6e5b3e")

                        hbox:
                            spacing 16
                            xsize CASEFILE_CONTENT_WIDTH

                            frame:
                                xsize 971
                                ysize 236
                                background Solid("#e9dec8")
                                padding (16, 14)

                                vbox:
                                    spacing 6
                                    xsize 939
                                    text "WHAT HAPPENED" style "casefile_section_title"
                                    text "On 31 Dec 2020, Bologna's Labour Court reviewed Deliveroo's \"Frank\" shift-booking system. Frank ranked riders by reliability. A missed booked shift, or a cancellation with less than 24 hours' notice, lowered that score and made later work harder to get." style "casefile_body"
                                    text "The court found the ranking discriminatory because illness, caregiving, and strike action were treated the same as an unexplained absence. Deliveroo had to change the system and publish the ruling." style "casefile_body"
                                    text "Episode characters and investigation are fictionalized." size 16 color "#3d2f22"

                            frame:
                                xsize 480
                                ysize 236
                                background Solid("#e9dec8")
                                padding (8, 8)

                                fixed:
                                    xysize (464, 220)

                                    add "images/bologna.jpg" crop (0, 30, 739, 260) xysize (464, 220)

                                    frame:
                                        xpos 0
                                        ypos 192
                                        xsize 464
                                        ysize 28
                                        background Solid("#101923dd")
                                        padding (10, 4)

                                        text "BOLOGNA COURTHOUSE" size 15 bold True color "#ffffff" yalign 0.5

                        vbox:
                            spacing 8
                            xsize CASEFILE_CONTENT_WIDTH

                            text "WHAT THIS CASE TEACHES" size 20 bold True color "#1f1812"

                            hbox:
                                spacing CASEFILE_CARD_SPACING
                                xsize CASEFILE_CONTENT_WIDTH

                                use casefile_learning_card(
                                    "01",
                                    "ASK WHY A SHIFT WAS MISSED",
                                    "A missed shift is not always misconduct. Illness, caregiving, and strike action are different from an unexplained absence."
                                )

                                use casefile_learning_card(
                                    "02",
                                    "WATCH WHO LOSES WORK",
                                    "A lower reliability score did more than look bad. It quietly reduced a rider's access to future shifts."
                                )

                                use casefile_learning_card(
                                    "03",
                                    "LET RIDERS CHALLENGE IT",
                                    "A fair system records the reason, explains the score, and leaves a human able to review and reverse a mistake."
                                )

                        vbox:
                            spacing 8
                            xsize CASEFILE_CONTENT_WIDTH

                            text "GO FURTHER" size 20 bold True color "#1f1812"

                            hbox:
                                spacing CASEFILE_CARD_SPACING
                                xsize CASEFILE_CONTENT_WIDTH

                                for resource in CASEFILE_RESOURCES:
                                    use casefile_resource_card(resource)

                        frame:
                            xsize CASEFILE_CONTENT_WIDTH
                            ysize 42
                            background Solid("#e9dec8")
                            padding (16, 8)

                            fixed:
                                xsize 1435
                                ysize 26
                                text "PAUSE & REFLECT" size 18 bold True color "#1f1812" yalign 0.5
                                text "Would you be alright with a score you could not impact, understand, or challenge?" size 18 bold True color "#1f1812" xalign 1.0 yalign 0.5

                        fixed:
                            xsize CASEFILE_CONTENT_WIDTH
                            ysize 44
                            text "END OF EPISODE 01" size 16 bold True color "#3d2f22" yalign 0.5
                            textbutton "CLOSE CASE FILE" style "casefile_close_button" action Return() xalign 1.0 yalign 0.5

screen casefile_learning_card(number, title, description):
    frame:
        xsize CASEFILE_CARD_WIDTH
        ysize 96
        background Solid("#e9dec8")
        padding (14, 10)

        vbox:
            spacing 6
            xsize 453

            hbox:
                spacing 8
                text number size 16 bold True color "#8d3026"
                text title size 16 bold True color "#1f1812"

            text description size 17 color "#1f1812" xsize 453

screen casefile_resource_card(resource):
    frame:
        xsize CASEFILE_CARD_WIDTH
        ysize 96
        background Solid("#e9dec8")
        padding (12, 8)

        hbox:
            xsize 457
            spacing 10

            vbox:
                xsize 355
                spacing 1

                text resource[0] size 16 bold True color "#8d3026"
                text resource[1] size 14 bold True color "#3d2f22"
                text resource[2] size 15 color "#1f1812" xsize 355

            textbutton "OPEN" style "casefile_resource_button" action OpenURL(resource[3]) yalign 0.5

style casefile_meta_label:
    color "#4d3d2c"
    size 15
    bold True

style casefile_meta_value:
    color "#1f1812"
    size 20
    bold True

style casefile_section_title:
    color "#8d3026"
    size 18
    bold True

style casefile_body:
    color "#1f1812"
    size 18
    line_spacing 3

style casefile_resource_button is button:
    background Solid("#385b70")
    hover_background Solid("#486f88")
    xminimum 88
    padding (12, 8)

style casefile_resource_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 15
    bold True

style casefile_close_button is button:
    background Solid("#82352b")
    hover_background Solid("#9b493c")
    padding (20, 10)

style casefile_close_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 17
    bold True
