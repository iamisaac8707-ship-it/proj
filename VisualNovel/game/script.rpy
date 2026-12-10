# 이 파일에 게임 스크립트를 입력합니다.

# image 문을 사용해 이미지를 정의합니다.
# image eileen happy = "eileen_happy.png"

# 게임에서 사용할 캐릭터를 정의합니다.
define e = Character('하은', color="#c8ffc8")
define i = Character('민준', color="#f6560c")
define flash = Fade(0.1, 0.0, 0.5, color = "#190b82")


default name = "주인공"
default lovePoint = 1 #lovePoint 호감도 점수!! 
define p = Character("[name]", color="#190b82")

default myKey = False #키가 없다!!

default menuset = set()

screen love_bar(): 
    text "♥" * lovePoint  xalign 0.9 yalign 0.03 size 40 color "#f6560c"
    if myKey: 
        text "🔑" xalign 0.9 yalign 0.07 size 40 


label morning():
    "아침이 밝았다!!!"
    "아아아"
    "참 힘들다!!"
    return 
# 여기에서부터 게임이 시작합니다.
label start:
    play music "audio/bgm_calm.mp3" fadein 1.0
    queue music "audio/bgm_tense.mp3"

    scene bg bg_past_park with pixellate #vpunch, hpunch , wipeleft, wiperight, pixellate
    show screen love_bar

    "{color=#f6560c}오늘은 2026년 9월 18일 입니다.{/color}" #내레이션...
    call morning
    
    $name = renpy.input("이름이 뭐야?", length = 10)
    p "나는 주인공이야 내이름은 [name]이지"


    stop music fadeout 1.0
    play sound "audio/sfx_door.mp3"

    "오늘 날씨 어떤것 같아??"
    menu : 
        "너무 좋은것 같아 ": 
            $lovePoint += 1
        "아 날씨 별로야!!" : 
            $lovePoint -= 1
        "그냥 그래 ":    
            $lovePoint = lovePoint

    "현재 호감도포인트는 [lovePoint]"

    jump search


label search :
    scene bg bg_past_park with pixellate #vpunch, hpunch , wipeleft, wiperight, pixellate
    "지금부터 나는 탐색을 해보자!!"
    if myKey : 
        jump start

    menu : 
        set menuset
        "어디부터 살펴볼까??"
        "교실을 찾아본다" : 
            jump classRoom
        "도서관을 찾아본다":
            jump library
        "복도를 살펴본다":
            jump hallWay
    
label classRoom :
    scene bg classroom_day with wipeleft
    e "우리는 교실로 이동했어!!"
    
    return 

label hallWay:
    scene bg hallway_day with fade
    i "우리는 복도로 이동했어!!"
    jump search

label library:
    scene bg library_evening with vpunch
    "앗 열쇠를 찾았다!!"
    $myKey = True
    jump search
   

