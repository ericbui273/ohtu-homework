*** Settings ***
Documentation     Robot Framework HTTP tests for the Kivi, paperi, sakset web application.
Resource          resources/web.resource
Suite Setup       Start Test Session


*** Test Cases ***
Homepage Shows Game Modes And Current Winning Rule
    ${response}=    Go To Home Page
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Kivi, paperi, sakset
    Should Contain    ${response.text}    Ihmistä vastaan
    Should Contain    ${response.text}    Tekoälyä vastaan
    Should Contain    ${response.text}    Parannettua tekoälyä vastaan
    Should Contain    ${response.text}    Voittoon tarvitaan vähintään 3 pistettä ja 2 pisteen johto.

Human Vs Human Round Is Recorded
    Reset Game
    Start Human Vs Human Game
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    Vastustaja: Ihminen
    ${response}=    Play Human Vs Human Round    k    k
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Tasapeli! Molemmat saavat yhden pisteen.
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    <strong>1</strong>Sinä / pelaaja 1
    Should Contain    ${response.text}    <strong>1</strong>Ihminen

Basic AI Round Is Played
    Reset Game
    Start Basic AI Game
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    Vastustaja: Tekoäly
    ${response}=    Play AI Round    k
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Sinä (Kivi) vastaan Tekoäly (Paperi)

Improved AI Round Is Played
    Reset Game
    Start Improved AI Game
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    Vastustaja: Parannettu tekoäly
    ${response}=    Play AI Round    s
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Sinä (Sakset) vastaan Parannettu tekoäly (Kivi)

First Side Needs Three Points And A Two Point Lead
    Reset Game
    Start Human Vs Human Game
    FOR    ${index}    IN RANGE    2
        ${response}=    Play Human Vs Human Round    k    p
    END
    FOR    ${index}    IN RANGE    3
        ${response}=    Play Human Vs Human Round    k    s
    END
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    <strong>3</strong>Sinä / pelaaja 1
    Should Contain    ${response.text}    <strong>2</strong>Ihminen
    Should Contain    ${response.text}    id="play-form"
    ${response}=    Play Human Vs Human Round    k    s
    Should Contain    ${response.text}    Peli päättyi! Sinä voitit!
    Should Contain    ${response.text}    <strong>4</strong>Sinä / pelaaja 1
    Should Contain    ${response.text}    Voittaja: Sinä
    Should Not Contain    ${response.text}    id="play-form"

Second Side Needs Three Points And A Two Point Lead
    Reset Game
    Start Human Vs Human Game
    FOR    ${index}    IN RANGE    2
        ${response}=    Play Human Vs Human Round    k    s
    END
    FOR    ${index}    IN RANGE    3
        ${response}=    Play Human Vs Human Round    k    p
    END
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    <strong>2</strong>Sinä / pelaaja 1
    Should Contain    ${response.text}    <strong>3</strong>Ihminen
    Should Contain    ${response.text}    id="play-form"
    ${response}=    Play Human Vs Human Round    k    p
    Should Contain    ${response.text}    Peli päättyi! Ihminen voitti!
    Should Contain    ${response.text}    <strong>4</strong>Ihminen
    Should Contain    ${response.text}    Voittaja: Ihminen
    Should Not Contain    ${response.text}    id="play-form"

Tie Points Keep The Game Going Until A Two Point Lead
    Reset Game
    Start Human Vs Human Game
    FOR    ${index}    IN RANGE    3
        ${response}=    Play Human Vs Human Round    k    k
    END
    ${response}=    Go To Home Page
    Should Contain    ${response.text}    <strong>3</strong>Sinä / pelaaja 1
    Should Contain    ${response.text}    <strong>3</strong>Ihminen
    Should Contain    ${response.text}    id="play-form"
    ${response}=    Play Human Vs Human Round    k    s
    ${response}=    Play Human Vs Human Round    k    s
    Should Contain    ${response.text}    Peli päättyi! Sinä voitit!
    Should Contain    ${response.text}    <strong>5</strong>Sinä / pelaaja 1
    Should Contain    ${response.text}    <strong>3</strong>Ihminen
    Should Contain    ${response.text}    Voittaja: Sinä
    Should Not Contain    ${response.text}    id="play-form"

AI Wins With A Two Point Lead
    Reset Game
    Start Basic AI Game
    FOR    ${move}    IN    k    p    s
        ${response}=    Play AI Round    ${move}
    END
    Should Contain    ${response.text}    Peli päättyi! Tekoäly voitti!
    Should Contain    ${response.text}    <strong>3</strong>Tekoäly
    Should Contain    ${response.text}    Voittaja: Tekoäly

Reset Clears Current Game
    Start Basic AI Game
    ${response}=    Play AI Round    p
    Reset Game
    ${response}=    Go To Home Page
    Should Not Contain    ${response.text}    Vastustaja:
