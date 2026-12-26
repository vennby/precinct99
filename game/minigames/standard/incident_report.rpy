default report_score = 0
default report_mit_risk_domain = None
default report_mit_risk_subdomain = None
default report_mit_additional_subdomains = []
default report_cset_problem_nature = None
default report_cset_physical_system = None
default report_cset_autonomy = None
default report_cset_end_user = None
default report_cset_public_sector = None
default report_missed_fields = []
default report_feedback = ""

init python:
    def report_toggle_option(selected, option, exclusive_option=None):
        updated = list(selected)

        if option in updated:
            updated.remove(option)
        else:
            if option == exclusive_option:
                return [option]

            if exclusive_option in updated:
                updated.remove(exclusive_option)

            updated.append(option)

        return updated

label incident_report_minigame(report_config, attempt=1):

    $ report_score = 0
    $ report_mit_risk_domain = None
    $ report_mit_risk_subdomain = None
    $ report_mit_additional_subdomains = []
    $ report_cset_problem_nature = None
    $ report_cset_physical_system = None
    $ report_cset_autonomy = None
    $ report_cset_end_user = None
    $ report_cset_public_sector = None
    $ report_missed_fields = []

    window hide
    call screen incident_report_form(report_config)
    window auto

    # Refresh the answer key after returning from screens saved with an older config.
    $ report_config = episode_01_incident_report_config()

    if report_mit_risk_domain == report_config["correct_mit_risk_domain"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("MIT risk domain")

    if report_mit_risk_subdomain == report_config["correct_mit_risk_subdomain"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("MIT primary subdomain")

    if set(report_mit_additional_subdomains) == set(report_config["correct_mit_additional_subdomains"]):
        $ report_score += 1
    else:
        $ report_missed_fields.append("MIT additional subdomains")

    if report_cset_problem_nature == report_config["correct_cset_problem_nature"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("CSETv0 problem nature")

    if report_cset_physical_system == report_config["correct_cset_physical_system"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("CSETv0 physical system")

    if report_cset_autonomy == report_config["correct_cset_autonomy"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("CSETv0 level of autonomy")

    if report_cset_end_user == report_config["correct_cset_end_user"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("CSETv0 nature of end user")

    if report_cset_public_sector == report_config["correct_cset_public_sector"]:
        $ report_score += 1
    else:
        $ report_missed_fields.append("CSETv0 public sector deployment")

    if report_score == 8:
        a "Eight for eight! Nice work, partner."
    else:
        $ report_feedback = ", ".join(report_missed_fields)
        a "I got [report_score] out of 8. Review these fields: [report_feedback]."

        if attempt == 1:
            a "Let's correct those classifications and file the report one more time."
            call incident_report_minigame(report_config, 2)
        else:
            a "We still missed some classifications, but we can move on to the next phase."

    return

screen incident_report_form(report_config):
    modal True
    default report_page = 1

    $ report_case_number = report_config["case_number"]
    $ report_officers = report_config["officers"]
    $ report_fields_completed = sum((
        report_mit_risk_domain is not None,
        report_mit_risk_subdomain is not None,
        bool(report_mit_additional_subdomains),
        report_cset_problem_nature is not None,
        report_cset_physical_system is not None,
        report_cset_autonomy is not None,
        report_cset_end_user is not None,
        report_cset_public_sector is not None,
    ))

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

                frame:
                    xfill True
                    ysize 108
                    background Solid("#ece1cb")
                    padding (34, 15)

                    hbox:
                        xfill True

                        vbox:
                            spacing 2
                            text "PRECINCT 99" size 16 bold True color "#493a29"
                            text "INCIDENT REPORT" size 34 bold True color "#30251a"
                            text "FORM 99-A  /  FIELD COPY" size 13 bold True color "#78654a"

                        null width 0 xfill True

                frame:
                    xfill True
                    yfill True
                    background Solid("#f3ead6")
                    padding (34, 18)

                    vbox:
                        spacing 6

                        hbox:
                            spacing 32

                            vbox:
                                spacing 3
                                text "CASE NO." style "report_meta_label"
                                text "[report_case_number]" style "report_meta_value"

                            vbox:
                                spacing 3
                                text "REPORTING OFFICER" style "report_meta_label"
                                text "[report_officers]" style "report_meta_value"

                            vbox:
                                spacing 3
                                text "STATUS" style "report_meta_label"
                                text "UNCATEGORIZED" style "report_meta_value"

                        frame:
                            xfill True
                            ysize 2
                            background Solid("#6e5b3e")

                        vbox:
                            spacing 2
                            if report_page == 1:
                                text "PAGE 1 OF 5  /  MIT RISK DOMAIN" size 18 bold True color "#30251a"
                                text "Start with the broad domain that best fits the incident." size 14 color "#6d5638"
                            elif report_page == 2:
                                text "PAGE 2 OF 5  /  MIT RISK SUBDOMAIN" size 19 bold True color "#30251a"
                                text "Choose one specific type of risk within the selected domain." size 15 color "#6d5638"
                            elif report_page == 3:
                                text "PAGE 3 OF 5  /  ADDITIONAL MIT SUBDOMAINS" size 18 bold True color "#30251a"
                                text "Select other applicable subdomains, or explicitly choose none." size 14 color "#6d5638"
                            elif report_page == 4:
                                text "PAGE 4 OF 5  /  CSETv0 SYSTEM PROFILE" size 18 bold True color "#30251a"
                                text "Classify the failure mode and the system involved." size 14 color "#6d5638"
                            else:
                                text "PAGE 5 OF 5  /  CSETv0 DEPLOYMENT PROFILE" size 18 bold True color "#30251a"
                                text "Classify how the system was used and who it served." size 14 color "#6d5638"

                        if report_page == 1:
                            frame:
                                xfill True
                                background Solid("#e9dec8")
                                padding (18, 16)

                                vbox:
                                    spacing 12
                                    hbox:
                                        spacing 8
                                        text "01." style "report_section_number"
                                        text "MIT AI RISK REPOSITORY DOMAIN" style "report_field_label"
                                    text "Select the domain that best describes the incident." style "report_field_hint"

                                    grid 2 4:
                                        xfill True
                                        spacing 9
                                        for option in report_config["mit_risk_domain_options"]:
                                            use report_choice_tile(
                                                option,
                                                option == report_mit_risk_domain,
                                                [
                                                    SetVariable("report_mit_risk_domain", option),
                                                    SetVariable("report_mit_risk_subdomain", None),
                                                    SetVariable("report_mit_additional_subdomains", [])
                                                ]
                                            )
                                        null
                        elif report_page == 2:
                            frame:
                                xfill True
                                background Solid("#e9dec8")
                                padding (18, 16)

                                vbox:
                                    spacing 12
                                    text "SELECTED DOMAIN" style "report_field_hint" size 14
                                    text "[report_mit_risk_domain]" style "report_field_label" size 18
                                    hbox:
                                        spacing 8
                                        text "02." style "report_section_number" size 17
                                        text "RISK SUBDOMAIN" style "report_field_label" size 17
                                    text "Choose the closest specific category." style "report_field_hint" size 14

                                    vbox:
                                        xsize 1320
                                        xalign 0.5
                                        spacing 8
                                        for option in report_config["mit_risk_subdomains_by_domain"][report_mit_risk_domain]:
                                            use report_choice_tile(
                                                option,
                                                option == report_mit_risk_subdomain,
                                                [
                                                    SetVariable("report_mit_risk_subdomain", option),
                                                    SetVariable("report_mit_additional_subdomains", [])
                                                ],
                                                72,
                                                17
                                            )
                        elif report_page == 3:
                            frame:
                                xfill True
                                background Solid("#e9dec8")
                                padding (18, 12)

                                vbox:
                                    spacing 8
                                    text "PRIMARY SUBDOMAIN" style "report_field_hint"
                                    text "[report_mit_risk_subdomain]" style "report_field_label"
                                    text "Choose every additional subdomain that applies. The primary selection is omitted." style "report_field_hint"

                                    viewport:
                                        xfill True
                                        ysize 400
                                        scrollbars "vertical"
                                        mousewheel True
                                        draggable True

                                        grid 2 13:
                                            xfill True
                                            spacing 7
                                            use report_choice_tile(
                                                report_config["no_additional_subdomains_option"],
                                                report_config["no_additional_subdomains_option"] in report_mit_additional_subdomains,
                                                SetVariable(
                                                    "report_mit_additional_subdomains",
                                                    report_toggle_option(
                                                        report_mit_additional_subdomains,
                                                        report_config["no_additional_subdomains_option"],
                                                        report_config["no_additional_subdomains_option"]
                                                    )
                                                ),
                                                76
                                            )
                                            for option in report_config["mit_risk_subdomain_options"]:
                                                if option != report_mit_risk_subdomain:
                                                    use report_choice_tile(
                                                        option,
                                                        option in report_mit_additional_subdomains,
                                                        SetVariable(
                                                            "report_mit_additional_subdomains",
                                                            report_toggle_option(
                                                                report_mit_additional_subdomains,
                                                                option,
                                                                report_config["no_additional_subdomains_option"]
                                                            )
                                                        ),
                                                        76
                                                    )
                                            null
                                            null
                        elif report_page == 4:
                            frame:
                                xfill True
                                background Solid("#f3ead6")
                                padding (16, 8)

                                vbox:
                                    spacing 10
                                    frame:
                                        xfill True
                                        background Solid("#e9dec8")
                                        padding (14, 8)

                                        vbox:
                                            spacing 6
                                            hbox:
                                                spacing 8
                                                text "04." style "report_section_number"
                                                text "CSETv0 PROBLEM NATURE" style "report_field_label"
                                            text "Which kind of AI failure does the case describe?" style "report_field_hint"

                                            grid 2 3:
                                                xfill True
                                                spacing 8
                                                for option in report_config["cset_problem_nature_options"]:
                                                    use report_choice_tile(
                                                        option,
                                                        option == report_cset_problem_nature,
                                                        SetVariable("report_cset_problem_nature", option),
                                                        54
                                                    )
                                                null

                                    frame:
                                        xfill True
                                        background Solid("#e9dec8")
                                        padding (14, 8)

                                        vbox:
                                            spacing 6
                                            hbox:
                                                spacing 8
                                                text "05." style "report_section_number"
                                                text "CSETv0 PHYSICAL SYSTEM" style "report_field_label"
                                            text "Choose the type of system involved in this incident." style "report_field_hint"

                                            grid 3 2:
                                                xfill True
                                                spacing 8
                                                for option in report_config["cset_physical_system_options"]:
                                                    use report_choice_tile(
                                                        option,
                                                        option == report_cset_physical_system,
                                                        SetVariable("report_cset_physical_system", option),
                                                        54
                                                    )
                        else:
                            frame:
                                xfill True
                                background Solid("#f3ead6")
                                padding (18, 16)

                                vbox:
                                    spacing 12

                                    frame:
                                        xfill True
                                        background Solid("#e9dec8")
                                        padding (14, 8)

                                        vbox:
                                            spacing 6
                                            hbox:
                                                spacing 8
                                                text "06." style "report_section_number"
                                                text "CSETv0 LEVEL OF AUTONOMY" style "report_field_label"
                                            text "How independently did the system act?" style "report_field_hint"

                                            grid 2 2:
                                                xfill True
                                                spacing 8
                                                for option in report_config["cset_autonomy_options"]:
                                                    use report_choice_tile(
                                                        option,
                                                        option == report_cset_autonomy,
                                                        SetVariable("report_cset_autonomy", option),
                                                        54
                                                    )

                                    frame:
                                        xfill True
                                        background Solid("#e9dec8")
                                        padding (14, 8)

                                        vbox:
                                            spacing 6
                                            hbox:
                                                spacing 8
                                                text "07." style "report_section_number"
                                                text "NATURE OF END USER" style "report_field_label"
                                            text "Who was the system designed to serve?" style "report_field_hint"

                                            grid 2 1:
                                                xfill True
                                                spacing 8
                                                for option in report_config["cset_end_user_options"]:
                                                    use report_choice_tile(
                                                        option,
                                                        option == report_cset_end_user,
                                                        SetVariable("report_cset_end_user", option),
                                                        50
                                                    )

                                    frame:
                                        xfill True
                                        background Solid("#e9dec8")
                                        padding (14, 8)

                                        vbox:
                                            spacing 6
                                            hbox:
                                                spacing 8
                                                text "08." style "report_section_number"
                                                text "PUBLIC SECTOR DEPLOYMENT" style "report_field_label"
                                            text "Was it deployed by or for the public sector?" style "report_field_hint"

                                            grid 2 1:
                                                xfill True
                                                spacing 8
                                                for option in report_config["cset_public_sector_options"]:
                                                    use report_choice_tile(
                                                        option,
                                                        option == report_cset_public_sector,
                                                        SetVariable("report_cset_public_sector", option),
                                                        50
                                                    )

                                    text "DATA INPUTS ON RECORD: [report_config['cset_data_inputs']]." size 14 color "#6d5638"

                        frame:
                            xfill True
                            background Solid("#e9dec8")
                            padding (15, 9)

                            fixed:
                                xfill True
                                ysize 46

                                vbox:
                                    xpos 0
                                    yalign 0.5
                                    spacing 2
                                    text "FORM COMPLETION" size 13 bold True color "#6d5638"
                                    text "[report_fields_completed] OF 8 CLASSIFICATIONS COMPLETE" size 16 bold True color "#30251a"

                                hbox:
                                    xalign 1.0
                                    yalign 0.5
                                    spacing 8

                                    if report_page == 1:
                                        textbutton "CONTINUE TO SUBDOMAIN" style "report_submit_button" action SetScreenVariable("report_page", 2) yalign 0.5 sensitive (report_mit_risk_domain is not None)
                                    elif report_page == 2:
                                        textbutton "PREVIOUS" style "report_page_button" action SetScreenVariable("report_page", 1) yalign 0.5
                                        textbutton "CONTINUE" style "report_submit_button" action SetScreenVariable("report_page", 3) yalign 0.5 sensitive (report_mit_risk_subdomain is not None)
                                    elif report_page == 3:
                                        textbutton "PREVIOUS" style "report_page_button" action SetScreenVariable("report_page", 2) yalign 0.5
                                        textbutton "CONTINUE" style "report_submit_button" action SetScreenVariable("report_page", 4) yalign 0.5 sensitive bool(report_mit_additional_subdomains)
                                    elif report_page == 4:
                                        textbutton "PREVIOUS" style "report_page_button" action SetScreenVariable("report_page", 3) yalign 0.5
                                        textbutton "CONTINUE" style "report_submit_button" action SetScreenVariable("report_page", 5) yalign 0.5 sensitive (report_cset_problem_nature is not None and report_cset_physical_system is not None)
                                    else:
                                        textbutton "PREVIOUS" style "report_page_button" action SetScreenVariable("report_page", 4) yalign 0.5
                                        textbutton "FILE REPORT" style "report_submit_button" action Return() yalign 0.5 sensitive (report_mit_risk_domain is not None and report_mit_risk_subdomain is not None and report_mit_additional_subdomains and report_cset_problem_nature is not None and report_cset_physical_system is not None and report_cset_autonomy is not None and report_cset_end_user is not None and report_cset_public_sector is not None)

screen report_choice_tile(label, selected, choice_action, tile_height=66, tile_text_size=15):
    frame:
        xfill True
        ysize tile_height
        background Solid("#6d8794" if selected else "#d0c0a6")
        padding (2, 2)

        textbutton label:
            style "report_choice_tile_button"
            text_size tile_text_size
            xfill True
            yfill True
            background Solid("#dce9ed" if selected else "#f7f0e2")
            hover_background Solid("#c9dce3")
            action choice_action

style report_meta_label:
    color "#78654a"
    size 13
    bold True

style report_meta_value:
    color "#30251a"
    size 18
    bold True

style report_section_number:
    color "#8d3026"
    size 16
    bold True

style report_field_label:
    color "#30251a"
    size 16
    bold True

style report_field_hint:
    color "#6d5638"
    size 13

style report_dropdown_button is button:
    background Solid("#f7f0e2")
    hover_background Solid("#e6d6b8")
    xfill True
    padding (10, 7)

style report_choice_tile_button is button:
    background Solid("#f7f0e2")
    hover_background Solid("#c9dce3")
    xfill True
    yfill True
    padding (10, 7)

style report_choice_tile_button_text is button_text:
    color "#30251a"
    hover_color "#253f4a"
    size 15
    xfill True
    xalign 0.5
    text_align 0.5

style report_submit_button is button:
    background Solid("#82352b")
    hover_background Solid("#9b493c")
    xminimum 190
    xmaximum 290
    padding (14, 10)

style report_submit_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 16
    bold True
    xalign 0.5
    text_align 0.5

style report_page_button is button:
    background Solid("#65737b")
    hover_background Solid("#7d8b92")
    xminimum 170
    xmaximum 270
    padding (14, 10)

style report_page_button_text is report_submit_button_text:
    size 14
