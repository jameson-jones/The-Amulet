# Automated playthrough tests (development only).
testsuite amulet:
    before testcase:
        $ _test.timeout = 120.0
    testcase full_marshal:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Go to investigate"
        advance until screen "choice"
        click "Go upstairs to the room he came from"
        advance until screen "input"
        type "Marshal! Corpus tuum est puparium meum!"
        keysym "K_RETURN"
        advance until screen "key_choice"
        click id "key_a"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_marshal_end.png"
    testcase wolves:
        run Start()
        advance until screen "timed_choice"
        pause until screen "ending_title" timeout 60.0
        pause 4.0
        screenshot "test_wolves_end.png"
    testcase eaten:
        run Start()
        advance until screen "timed_choice"
        click "Continue running around the castle"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_eaten_end.png"
    testcase trapped:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Leave the way you came"
        advance until screen "choice"
        click "Continue"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_trapped_end.png"
    testcase monster:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Leave the way you came"
        advance until screen "choice"
        click "Rest in the cabin"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_monster_end.png"
    testcase masterpiece:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Go to investigate"
        advance until screen "choice"
        click "Follow him down the hall to try and gain more information"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_masterpiece_end.png"
    testcase silent:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Go to investigate"
        advance until screen "choice"
        click "Go upstairs to the room he came from"
        advance until screen "input"
        type "Help"
        keysym "K_RETURN"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_silent_end.png"
    testcase anticlimactic:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Go to investigate"
        advance until screen "choice"
        click "Go upstairs to the room he came from"
        advance until screen "input"
        type "Marshal! Corpus tuum est puparium meum!"
        keysym "K_RETURN"
        advance until screen "key_choice"
        click id "key_b"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_anticlimactic_end.png"
    testcase typo_spell:
        run Start()
        advance until screen "timed_choice"
        click "Try to fit through the gap"
        advance until screen "choice"
        click "Go to investigate"
        advance until screen "choice"
        click "Go upstairs to the room he came from"
        advance until screen "input"
        type "marshall, CORPUS tum est puparum meum"
        keysym "K_RETURN"
        advance until screen "key_choice"
        click id "key_a"
        advance until screen "ending_title" timeout 110.0
        pause 4.0
        screenshot "test_typo_spell_end.png"
