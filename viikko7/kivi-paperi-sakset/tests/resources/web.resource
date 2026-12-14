*** Settings ***
Library    RequestsLibrary

*** Variables ***
${SERVER}    http://127.0.0.1:5001

*** Keywords ***
Start Test Session
    Create Session    kps    ${SERVER}
    Wait Until Keyword Succeeds    20x    250ms    Health Endpoint Responds

Health Endpoint Responds
    ${response}=    GET On Session    kps    /health
    Should Be Equal As Integers    ${response.status_code}    200

Go To Home Page
    ${response}=    GET On Session    kps    /
    RETURN    ${response}

Start Human Vs Human Game
    ${data}=    Create Dictionary    game_type=a
    ${response}=    POST On Session    kps    /start    data=${data}    allow_redirects=True
    Should Be Equal As Integers    ${response.status_code}    200

Start Basic AI Game
    ${data}=    Create Dictionary    game_type=b
    ${response}=    POST On Session    kps    /start    data=${data}    allow_redirects=True
    Should Be Equal As Integers    ${response.status_code}    200

Start Improved AI Game
    ${data}=    Create Dictionary    game_type=c
    ${response}=    POST On Session    kps    /start    data=${data}    allow_redirects=True
    Should Be Equal As Integers    ${response.status_code}    200

Play Human Vs Human Round
    [Arguments]    ${first_move}=k    ${second_move}=k
    ${data}=    Create Dictionary    first_move=${first_move}    second_move=${second_move}
    ${response}=    POST On Session    kps    /play    data=${data}    allow_redirects=True
    RETURN    ${response}

Play AI Round
    [Arguments]    ${first_move}=k
    ${data}=    Create Dictionary    first_move=${first_move}
    ${response}=    POST On Session    kps    /play    data=${data}    allow_redirects=True
    RETURN    ${response}

Reset Game
    ${response}=    POST On Session    kps    /reset    allow_redirects=True
    Should Be Equal As Integers    ${response.status_code}    200
