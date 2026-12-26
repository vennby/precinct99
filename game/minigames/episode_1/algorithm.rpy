default algorithm_input = None
default algorithm_gate = None
default algorithm_selected = None
default algorithm_tested = False
default algorithm_feedback = "Add components to the net, then run the case test."

define ALGORITHM_COMPONENTS = {
    "reason": ("input", "Reason for cancellation"),
    "rating": ("input", "Customer rating"),
    "accept": ("input", "Acceptance rate"),
    "tenure": ("input", "Months on platform"),
    "speed": ("input", "Avg delivery time"),
    "verify": ("gate", "Reason verification"),
    "any_reason": ("gate", "Accept any reason"),
    "notice": ("gate", "24-hour notice check"),
    "recent": ("gate", "Recent-shift weight"),
}

define ALGORITHM_HOMES = {
    "reason": (104, 658),
    "rating": (346, 658),
    "accept": (588, 658),
    "tenure": (830, 658),
    "speed": (1072, 658),
    "verify": (104, 710),
    "any_reason": (346, 710),
    "notice": (588, 710),
    "recent": (830, 710),
}

init python:
    def algorithm_reset_state():
        renpy.store.algorithm_input = None
        renpy.store.algorithm_gate = None
        renpy.store.algorithm_selected = None
        renpy.store.algorithm_tested = False
        renpy.store.algorithm_feedback = "Add components to the net, then run the case test."

    def algorithm_net_image():
        input_key = "input" if renpy.store.algorithm_input else "empty"
        gate_key = "gate" if renpy.store.algorithm_gate else "empty"
        return "images/episode_1/net/net_%s_%s.png" % (input_key, gate_key)

    def algorithm_reason_connected():
        return renpy.store.algorithm_input == "reason"

    def algorithm_verify_gate():
        return renpy.store.algorithm_gate == "verify"

    def algorithm_any_reason_gate():
        return renpy.store.algorithm_gate == "any_reason"

    def algorithm_strike_high():
        if algorithm_reason_connected() and algorithm_verify_gate():
            return True
        if algorithm_reason_connected() and algorithm_any_reason_gate():
            return True
        return False

    def algorithm_unexplained_low():
        if algorithm_reason_connected() and algorithm_any_reason_gate():
            return False
        return True

    def algorithm_is_solved():
        return algorithm_strike_high() and algorithm_unexplained_low() and algorithm_reason_connected() and algorithm_verify_gate()

    def algorithm_status_label():
        if not renpy.store.algorithm_tested:
            if renpy.store.algorithm_input or renpy.store.algorithm_gate:
                return "UNTESTED"
            return "ORIGINAL NET"
        if algorithm_is_solved():
            return "TEST PASSED"
        return "TEST FAILED"

    def algorithm_invalidate_test():
        renpy.store.algorithm_tested = False

    def algorithm_place(component_id, slot_name):
        component = ALGORITHM_COMPONENTS.get(component_id)
        if component is None:
            return False

        kind, label = component

        if slot_name == "input_slot":
            if kind != "input":
                renpy.store.algorithm_feedback = label + " does not fit the input node."
                return False
            renpy.store.algorithm_input = component_id
        elif slot_name == "gate_slot":
            if kind != "gate":
                renpy.store.algorithm_feedback = label + " does not fit the check box."
                return False
            renpy.store.algorithm_gate = component_id
        else:
            return False

        algorithm_invalidate_test()
        renpy.store.algorithm_feedback = "Component added. Run the case test to score the two riders."
        return True

    def algorithm_snap_component(drag):
        home = ALGORITHM_HOMES.get(getattr(drag, "drag_name", None))
        if home is None:
            return
        drag.snap(home[0], home[1], 0)

    def algorithm_snap_tray():
        group = renpy.get_widget("algorithm_net_screen", "net_drags")
        if group is None:
            return

        for component_id, home in ALGORITHM_HOMES.items():
            drag = group.get_child_by_name(component_id)
            if drag is not None:
                drag.snap(home[0], home[1], 0)
            if component_id in group.positions:
                old = group.positions[component_id]
                old_position = old[2] if len(old) == 3 else None
                group.positions[component_id] = (home[0], home[1], old_position)

    def algorithm_component_dragged(drags, drop):
        if not drags:
            return

        component_id = drags[0].drag_name
        if drop is None:
            renpy.store.algorithm_feedback = "Drop an input on the lower node, or a check on the box beside it."
        else:
            algorithm_place(component_id, drop.drag_name)

        renpy.store.algorithm_selected = None
        for drag in drags:
            algorithm_snap_component(drag)
        algorithm_snap_tray()
        renpy.restart_interaction()

    def algorithm_component_clicked(drag):
        component = ALGORITHM_COMPONENTS.get(drag.drag_name)
        if component is None:
            return

        renpy.store.algorithm_selected = drag.drag_name
        if component[0] == "input":
            renpy.store.algorithm_feedback = "Selected " + component[1] + ". Drop or click the lower input node."
        else:
            renpy.store.algorithm_feedback = "Selected " + component[1] + ". Drop or click the check box."
        renpy.restart_interaction()

    def algorithm_slot_clicked(drag):
        selected = renpy.store.algorithm_selected
        if selected is None:
            if drag.drag_name == "input_slot" and renpy.store.algorithm_input:
                renpy.store.algorithm_input = None
                algorithm_invalidate_test()
                renpy.store.algorithm_feedback = "Input removed. Run the case test after the next change."
            elif drag.drag_name == "gate_slot" and renpy.store.algorithm_gate:
                renpy.store.algorithm_gate = None
                algorithm_invalidate_test()
                renpy.store.algorithm_feedback = "Check removed. Run the case test after the next change."
            elif drag.drag_name == "input_slot":
                renpy.store.algorithm_feedback = "Drag an input here, or click an input and then this node."
            else:
                renpy.store.algorithm_feedback = "Drag a check here, or click a check and then this box."
            renpy.restart_interaction()
            return

        algorithm_place(selected, drag.drag_name)
        renpy.store.algorithm_selected = None
        algorithm_snap_tray()
        renpy.restart_interaction()

    def algorithm_drop_allowed(drop, drags):
        return drop.drag_name in ("input_slot", "gate_slot")

    def algorithm_run_test():
        renpy.store.algorithm_tested = True
        if algorithm_is_solved():
            renpy.store.algorithm_feedback = "Test passed. The two riders no longer receive the same score."
        elif not renpy.store.algorithm_input and not renpy.store.algorithm_gate:
            renpy.store.algorithm_feedback = "Test finished on the original net. Both riders still receive the same score."
        else:
            renpy.store.algorithm_feedback = "Test failed. Review the two rider scores and try another combination."
        renpy.restart_interaction()

    def algorithm_reset_board():
        algorithm_reset_state()
        algorithm_snap_tray()
        renpy.restart_interaction()

label algorithm_minigame:

    $ algorithm_reset_state()

    window hide
    call screen algorithm_net_screen
    window auto

    a "The algorithm now takes delivery riders' {b}reasons into consideration{/b} while calculating the reliability score!"

    return

screen algorithm_net_screen():
    modal True
    on "show" action SetVariable("quick_menu", False)
    on "hide" action SetVariable("quick_menu", True)

    $ tested = algorithm_tested
    $ solved = algorithm_is_solved()
    $ strike_high = algorithm_strike_high()
    $ unexplained_low = algorithm_unexplained_low()
    $ input_label = ALGORITHM_COMPONENTS[algorithm_input][1] if algorithm_input else "Add input"
    $ gate_label = ALGORITHM_COMPONENTS[algorithm_gate][1] if algorithm_gate else "Add check"
    $ status_label = algorithm_status_label()
    $ can_apply = tested and solved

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

            fixed:
                xsize 1535
                ysize 820

                frame:
                    xpos 0
                    ypos 0
                    xsize 1535
                    ysize 78
                    background Solid("#ece1cb")
                    padding (24, 10, 16, 10)

                    hbox:
                        xfill True

                        vbox:
                            spacing 1
                            text "ALGORITHM REVIEW" size 28 bold True color "#30251a"
                            text "CASE 01  /  DELIVERU RELIABILITY NET" size 13 bold True color "#78654a"

                        null width 0 xfill True

                        vbox:
                            yalign 0.5
                            spacing 2
                            xalign 1.0
                            text "STATUS" size 12 bold True color "#78654a" xalign 1.0 text_align 1.0
                            text status_label size 18 bold True color ("#2c6e49" if can_apply else "#8d3026") xalign 1.0 text_align 1.0

                text "Drag inputs and gates into the neural network, and see what makes sense. Remember, the algorithm should be beneficial to both the company and the riders." xpos 24 ypos 88 size 16 color "#30251a" xsize 1487

                fixed:
                    xpos 12
                    ypos 114
                    xsize 1040
                    ysize 528

                    add algorithm_net_image()

                    text "Login consistency" xpos 264 ypos 56 xanchor 1.0 yanchor 0.5 size 17 color "#30251a"
                    text "Cancellation periods" xpos 264 ypos 148 xanchor 1.0 yanchor 0.5 size 17 color "#30251a"
                    text "Shift attendance" xpos 264 ypos 240 xanchor 1.0 yanchor 0.5 size 17 color "#30251a"
                    text "Availability in peak hours" xpos 264 ypos 332 xanchor 1.0 yanchor 0.5 size 17 color "#30251a"
                    text input_label xpos 264 ypos 424 xanchor 1.0 yanchor 0.5 size 17 bold True color ("#8a7354" if algorithm_input is None else "#30251a")

                    text "High reliability" xpos 882 ypos 148 yanchor 0.5 size 16 bold True color "#30251a"
                    text "Low reliability" xpos 882 ypos 332 yanchor 0.5 size 16 bold True color "#30251a"

                    fixed:
                        xpos 356
                        ypos 384
                        xsize 260
                        ysize 80

                        text gate_label:
                            xalign 0.5
                            yalign 0.5
                            xsize 236
                            size 16
                            bold True
                            color ("#8a7354" if algorithm_gate is None else "#30251a")
                            text_align 0.5

                vbox:
                    xpos 1092
                    ypos 114
                    spacing 10
                    xsize 423

                    frame:
                        xfill True
                        ysize 168
                        background Solid("#e9dec8")
                        padding (14, 12)

                        vbox:
                            spacing 6
                            text "PROTECTED CANCELLATION" size 13 bold True color "#8d3026"
                            text "A rider cancelled a booked shift for a legally protected reason." size 15 color "#30251a" xsize 395
                            if tested:
                                text ("HIGH RELIABILITY" if strike_high else "LOW RELIABILITY") size 20 bold True color ("#2c6e49" if strike_high else "#8d3026")
                                text ("This rider is no longer scored as a missed shift." if strike_high else "This rider is still scored as a missed shift.") size 14 color "#3d2f22" xsize 395
                            else:
                                text "NOT TESTED" size 20 bold True color "#78654a"
                                text "Run the case test to score this rider." size 14 color "#3d2f22" xsize 395

                    frame:
                        xfill True
                        ysize 168
                        background Solid("#e9dec8")
                        padding (14, 12)

                        vbox:
                            spacing 6
                            text "UNEXPLAINED ABSENCE" size 13 bold True color "#8d3026"
                            text "A rider missed a booked shift and gave no reason." size 15 color "#30251a" xsize 395
                            if tested:
                                text ("LOW RELIABILITY" if unexplained_low else "HIGH RELIABILITY") size 20 bold True color ("#2c6e49" if unexplained_low else "#8d3026")
                                text ("This rider is still scored as a missed shift." if unexplained_low else "This rider is no longer scored as a missed shift.") size 14 color "#3d2f22" xsize 395
                            else:
                                text "NOT TESTED" size 20 bold True color "#78654a"
                                text "Run the case test to score this rider." size 14 color "#3d2f22" xsize 395

                    frame:
                        xfill True
                        ysize 164
                        background Solid("#e9dec8")
                        padding (14, 12)

                        vbox:
                            spacing 6
                            text "CASE CHECK" size 13 bold True color "#8d3026"
                            text "A fair fix has to tell these two riders apart." size 15 color "#30251a" xsize 395
                            if tested:
                                text ("CASES DIFFER" if (strike_high and unexplained_low) else "CASES STILL MATCH") size 18 bold True color ("#2c6e49" if (strike_high and unexplained_low) else "#8d3026")
                            else:
                                text "WAITING FOR TEST" size 18 bold True color "#78654a"
                            text algorithm_feedback size 14 color "#30251a" xsize 395

                frame:
                    xpos 16
                    ypos 646
                    xsize 1503
                    ysize 118
                    background Solid("#ece1cb")
                    padding (12, 8)

                text "INPUT" xpos 28 ypos 670 size 13 bold True color "#8d3026"
                text "CHECK" xpos 28 ypos 722 size 13 bold True color "#8d3026"

                draggroup:
                    id "net_drags"
                    xpos 0
                    ypos 0
                    xsize 1535
                    ysize 766

                    drag:
                        drag_name "input_slot"
                        draggable False
                        droppable True
                        drop_allowable algorithm_drop_allowed
                        clicked algorithm_slot_clicked
                        xpos 160
                        ypos 456

                        frame:
                            xysize (190, 160)
                            background Solid("#00000000")

                    drag:
                        drag_name "gate_slot"
                        draggable False
                        droppable True
                        drop_allowable algorithm_drop_allowed
                        clicked algorithm_slot_clicked
                        xpos 352
                        ypos 450

                        frame:
                            xysize (320, 160)
                            background Solid("#00000000")

                    for component_id, component in ALGORITHM_COMPONENTS.items():
                        $ home = ALGORITHM_HOMES[component_id]
                        $ selected = algorithm_selected == component_id
                        $ is_input = component[0] == "input"
                        drag:
                            drag_name component_id
                            draggable True
                            droppable False
                            mouse_drop True
                            drag_offscreen False
                            dragged algorithm_component_dragged
                            clicked algorithm_component_clicked
                            xpos home[0]
                            ypos home[1]

                            frame:
                                xysize (230, 42)
                                background Solid("#4a3420" if selected else "#5a3d24")
                                padding (2, 2)

                                frame:
                                    xfill True
                                    yfill True
                                    background Solid("#4a3420" if selected else ("#c99a5c" if is_input else "#76502e"))
                                    padding (8, 4)
                                    text component[1] size 13 bold True color ("#f3ead6" if selected or not is_input else "#30251a") xalign 0.5 yalign 0.5 text_align 0.5

                text "Drag or click components onto the net, then run the case test." xpos 24 ypos 778 size 14 color "#3d2f22"

                fixed:
                    xpos 0
                    ypos 766
                    xsize 1515
                    ysize 46

                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 10

                        textbutton "RESET" style "algorithm_reset_button" action Function(algorithm_reset_board)
                        textbutton "RUN TEST" style "algorithm_test_button" action Function(algorithm_run_test)
                        textbutton "APPLY FIX" style "algorithm_submit_button" action Return() sensitive can_apply

style algorithm_reset_button is button:
    background Solid("#8a7354")
    hover_background Solid("#a08862")
    padding (16, 10)

style algorithm_reset_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 15
    bold True

style algorithm_test_button is button:
    background Solid("#76502e")
    hover_background Solid("#8d6238")
    padding (16, 10)

style algorithm_test_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 15
    bold True

style algorithm_submit_button is button:
    background Solid("#82352b")
    hover_background Solid("#9b493c")
    insensitive_background Solid("#b7a89a")
    padding (18, 10)

style algorithm_submit_button_text is button_text:
    color "#ffffff"
    hover_color "#ffffff"
    insensitive_color "#f3ead6"
    size 16
    bold True
