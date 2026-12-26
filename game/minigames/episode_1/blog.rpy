default blog_headline_choice = None
default blog_ruling_choice = None
default blog_response_choice = None
default blog_score = 0

define BLOG_HEADLINE_SNIPPETS = (
    ("Italian court finds DeliverU's rider absence algorithm discriminatory", True),
    ("Court bans every algorithm used by food-delivery companies", False),
    ("Court says DeliverU's absence algorithm treated riders fairly", False),
)

define BLOG_RULING_SNIPPETS = (
    ("The court found the system penalized riders for missed shifts without asking why they were absent, a practice it found discriminatory.", True),
    ("The court found DeliverU always asked riders for the reasons behind every absence.", False),
    ("The court ruled that every missed shift was deliberate worker misconduct.", False),
)

define BLOG_RESPONSE_SNIPPETS = (
    ("DeliverU must amend the algorithm and publicize the ruling and its changes on the company's website.", True),
    ("DeliverU can keep the system unchanged and does not need to publish the ruling.", False),
    ("DeliverU decided to shut down all algorithmic tools worldwide.", False),
)

label blog_writing_minigame:

    $ blog_headline_choice = None
    $ blog_ruling_choice = None
    $ blog_response_choice = None
    $ blog_score = 0

    while blog_score < 3:
        window hide
        call screen deliveroo_blog_editor
        window auto

        $ blog_score = (
            int(BLOG_HEADLINE_SNIPPETS[blog_headline_choice][1])
            + int(BLOG_RULING_SNIPPETS[blog_ruling_choice][1])
            + int(BLOG_RESPONSE_SNIPPETS[blog_response_choice][1])
        )

        if blog_score == 3:
            a "The article is live on the company website, and every section accurately reflects the ruling and required changes."
            hide amy
            show holt at left
            h "Clear, careful, and properly attributed. Good work."
        else:
            a "Some selected wording needs a correction before this can stay published."
            hide amy
            show holt at left
            h "Let's make sure the court's finding and the company's obligations are stated accurately."

        hide holt
        show amy at left

    return

screen blog_snippet_choice(snippet_text, selected, choice_var, choice_index):
    button:
        style ("blog_snippet_selected" if selected else "blog_snippet_button")
        action SetVariable(choice_var, choice_index)
        xfill True
        ysize 67

        text snippet_text:
            xalign 0.0
            yalign 0.5
            xfill True
            text_align 0.0
            size 20
            color ("#16343e" if selected else "#26353b")

screen deliveroo_blog_editor():
    modal True

    add Solid("#101923dd")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1760
        ysize 1000
        background Solid("#eaf0f2")
        padding (32, 24)

        vbox:
            spacing 14

            hbox:
                xfill True
                vbox:
                    text "CHANGELOG PUBLICATION" size 38 bold True color "#22313a"
                    text "Choose one snippet for each section to ensure that the right information is disseminated." size 22 color "#39474e"

            hbox:
                spacing 14

                frame:
                    xsize 915
                    ysize 790
                    background Solid("#dce5e7")
                    padding (18, 12)

                    vbox:
                        spacing 12
                        xfill True
                        yfill True

                        vbox:
                            spacing 6
                            xfill True

                            text "1. HEADLINE" size 20 bold True color "#33434b"
                            for index, snippet in enumerate(BLOG_HEADLINE_SNIPPETS):
                                use blog_snippet_choice(snippet[0], blog_headline_choice == index, "blog_headline_choice", index)

                        vbox:
                            spacing 6
                            xfill True

                            text "2. WHAT THE COURT FOUND" size 20 bold True color "#33434b"
                            for index, snippet in enumerate(BLOG_RULING_SNIPPETS):
                                use blog_snippet_choice(snippet[0], blog_ruling_choice == index, "blog_ruling_choice", index)

                        vbox:
                            spacing 6
                            xfill True

                            text "3. COMPANY RESPONSE" size 20 bold True color "#33434b"
                            for index, snippet in enumerate(BLOG_RESPONSE_SNIPPETS):
                                use blog_snippet_choice(snippet[0], blog_response_choice == index, "blog_response_choice", index)

                frame:
                    xsize 760
                    ysize 790
                    background Solid("#fffdf7")
                    padding (28, 24)

                    vbox:
                        spacing 12

                        text "DELIVERU | COMPANY NEWS" size 23 bold True color "#287284"
                        text "LEGAL UPDATE / BOLOGNA" size 15 bold True color "#8d3026"

                        add "images/bologna.jpg" crop (0, 40, 739, 336) xysize (704, 320)
                        text "Bologna, Italy" size 14 color "#68777b"

                        if blog_headline_choice is None:
                            text "Choose a headline..." size 28 bold True color "#26353b"
                        else:
                            text (BLOG_HEADLINE_SNIPPETS[blog_headline_choice][0]) size 28 bold True color "#26353b"

                        if blog_ruling_choice is None:
                            text "The court's finding will appear here." size 20 color "#39474e"
                        else:
                            text (BLOG_RULING_SNIPPETS[blog_ruling_choice][0]) size 20 color "#39474e"

                        if blog_response_choice is None:
                            text "The company's response will appear here." size 20 color "#39474e"
                        else:
                            text (BLOG_RESPONSE_SNIPPETS[blog_response_choice][0]) size 20 color "#39474e"

            hbox:
                xfill True
                textbutton "Publish to company website" style "blog_publish_button" action Return() xalign 1.0 sensitive (blog_headline_choice is not None and blog_ruling_choice is not None and blog_response_choice is not None)

style blog_snippet_button is button:
    background Solid("#f7f8f6")
    hover_background Solid("#e4eef1")
    xfill True
    ysize 67
    padding (14, 10)

style blog_snippet_selected is button:
    background Solid("#c5dde6")
    hover_background Solid("#b4d2dd")
    xfill True
    ysize 67
    padding (14, 10)

style blog_publish_button is button:
    background Solid("#2c6e49")
    hover_background Solid("#398a5d")
    padding (18, 10)

style blog_publish_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 22