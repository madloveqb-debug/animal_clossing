import json
import os
import random
from data.creatures import INSECTS, FISH, SEA_CREATURES
from data.items import ITEMS
from data.villagers import (
    ALL_VILLAGERS,
    GREETINGS,
    EXTRA_DIALOGUES,
    TALK_REPLIES,
    RESPONSE_C,
    DAISY_MAE_GREETING,
)

# ==========================================
# 1. 초기 상태 및 시간/저장 데이터 설정
# ==========================================
DAYS = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
TIMES = ["오전", "오후"]
SAVES_DIR = os.path.join(os.path.dirname(__file__), "saves")

# 1,000벨 이상 가구/옷 선물 후보 목록
HIGH_VALUE_RETURN_GIFTS = [
    "도트 소파",
    "원목 테이블",
    "체크무늬 원피스",
    "트렌치코트",
    "스노우볼",
]

game_state = {
    "village_name": "",
    "player_name": "",
    "bells": 5000,  # 초기 소지금
    "loan": 1000000,  # 너굴 대출금
    "quarter_reward_given": False,  # 1/4 상환 주민 추가 여부
    "full_reward_given": False,  # 전액 상환 주민 추가 여부
    "villagers": [],  # 현재 마을 주민 리스트
    "talk_counts": {},  # 주민별 대화 횟수
    "affinity": {},  # 주민별 친밀도 ("상" / "하")
    "inventory": [],  # 인벤토리 (채집물, 아이템 등)
    "turnip_count": 0,  # 보유 중인 무 개수
    "turnip_prices": [],  # 12개 시점(월 오전 ~ 토 오후) 무값 그래프
    "time_index": 0,  # 0(월요일 오전) ~ 13(일요일 오후) 총 14타임
    "week_count": 1,  # 경과 주차
    "visitors": [],  # 우리 마을에 놀러 온 방문객 이름 목록
    "visiting_village": None,  # 현재 다른 마을에 놀러 간 상태라면 대상 마을 이름
    "visitors": [],  # 우리 마을에 놀러 온 방문객 이름 목록
    "visiting_village": None,  # 현재 다른 마을에 놀러 간 상태라면 대상 마을 이름
    "guestbook": [],  # 우리 마을에 남겨진 방명록 목록"week": 1,  # 현재 주차
    "week_count": 1, # 현재 주차(기존 코드의 week_count와 맞춤)
    "last_move_week": 0,  # 마지막으로 이사 이벤트가 발생한 주차
}

# ==========================================
# 2. 사용자 정의 함수 (기능별 모듈화)
# ==========================================


def get_current_time_str():
    """현재 주차, 요일, 오전/오후를 문자열로 반환"""
    day = DAYS[game_state["time_index"] // 2]
    period = TIMES[game_state["week_count"] % 2]
    return f"{game_state['week_count']}주차 {day} {period}"


def generate_turnip_graph(base_price):
    """월요일 오전(index 0) ~ 토요일 오후(index 11)까지 12개 시점 무값 그래프 생성"""
    graph = []
    current = base_price
    for _ in range(12):
        change_rate = random.choice([-0.25, -0.1, 0.05, 0.2, 0.45, 0.8])
        next_price = max(30, int(current * (1 + change_rate)))
        graph.append(next_price)
        current = next_price
    return graph


def get_current_turnip_price():
    """현재 시점의 너굴상점 무 판매가 반환 (월 오전~토 오후: 0~11)"""
    if 0 <= game_state["time_index"] <= 11 and game_state["turnip_prices"]:
        return game_state["turnip_prices"][game_state["time_index"]]
    return None


def check_turnip_rot_on_week_rollover():
    """일주일이 지나 새로운 주(일요일 오전 이후 또는 새 주 진입)가 될 때 무 썩음 처리"""
    if game_state["turnip_count"] > 0:
        rotten = game_state["turnip_count"]
        game_state["turnip_count"] = 0
        print(f"\n🥀 {rotten}개의 무가 썩어서 버려졌습니다")


def advance_time():
    """'저장하기' 입력 시 다음 타임으로 시간 이동 (14타임 경과 시 1주 경과)"""
    prev_index = game_state["time_index"]
    next_index = (prev_index + 1) % 14

    if prev_index == 11 and next_index == 12:
        check_turnip_rot_on_week_rollover()

    if prev_index == 13 and next_index == 0:
        game_state["week_count"] += 1
        check_weekly_move_event()

    game_state["time_index"] = next_index
    print(
        f"\n💾 저장이 완료되었습니다! 시간이 흘러 현재는 [{get_current_time_str()}] 입니다."
    )

    current_price = get_current_turnip_price()
    if current_price is not None:
        print(f"📈 현재 너굴상점 무 시세: {current_price}벨")


def update_affinity_after_talk(villager):
    """대화 횟수 2회 이상 시 친밀도를 '상'으로 승급"""
    count = game_state["talk_counts"].get(villager, 0) + 1
    game_state["talk_counts"][villager] = count

    if count >= 2 and game_state["affinity"].get(villager) != "상":
        game_state["affinity"][villager] = "상"
        print(
            f"💖 {villager}님과 {count}번 대화하여 친밀도가 [하]에서 [상]으로 올라갔습니다! 이제 선물 주기(B)가 가능합니다!"
        )


def add_random_villagers(count):
    """중복되지 않게 새로운 동물 주민을 마을에 영입하고 초기 친밀도('하') 설정"""
    available = [v for v in ALL_VILLAGERS.keys() if v not in game_state["villagers"]]
    if not available:
        print("더 이상 새로 올 수 있는 주민이 없습니다.")
        return

    new_comers = random.sample(available, min(count, len(available)))
    game_state["villagers"].extend(new_comers)
    for villager in new_comers:
        game_state["affinity"][villager] = "하"
        game_state["talk_counts"][villager] = 0
    print(
        f"\n🎉 새로운 주민이 왔습니다! [{', '.join(new_comers)}] 주민이 이사를 왔어요!"
    )
    
def say_goodbye_to_villager(villager_name):
    """이사 떠나는 주민의 작별 인사 출력"""
    personality = ALL_VILLAGERS.get(villager_name, "친절함")
    extra_line = random.choice(EXTRA_DIALOGUES.get(personality, ["그동안 정말 고마웠어!"]))
    print(f"\n🧳 {villager_name}: 대표님, 그동안 함께한 시간 정말 소중했어요.")
    print(f'💬 {villager_name}: "{extra_line}"')
    print(f"👋 {villager_name}님이 따뜻한 작별 인사를 남기고 다른 마을로 떠났습니다.")


def check_weekly_move_event():
    """주 1회 랜덤 주민이 이사를 문의하고, '응' 선택 시 작별 후 새 주민이 이사 옴"""
    current_week = game_state.get("week", 1)
    if game_state.get("last_move_week", 0) >= current_week:
        return

    villagers = game_state.get("villagers", [])
    if not villagers:
        return

    # 이번 주 이사 이벤트를 한 번 체크한 것으로 기록
    game_state["last_move_week"] = current_week

    moving_villager = random.choice(villagers)
    print(f"\n📦 [{current_week}주차 이사 소식] {moving_villager}님이 다가와 조심스럽게 말을 겁니다.")
    print(f'💬 {moving_villager}: "저기... 새로운 곳에서도 새로운 경험을 해보고 싶은데, 이사가도 될까요?"')

    while True:
        choice = input("이사를 허락할까요? (응 / 아니): ").strip()
        if choice in ("응", "아니"):
            break
        print("'응' 또는 '아니' 중에서 입력해주세요.")

    if choice == "응":
        say_goodbye_to_villager(moving_villager)
        game_state["villagers"].remove(moving_villager)
        game_state.get("affinity", {}).pop(moving_villager, None)

        # 기존 주민 및 방금 떠난 주민과 겹치지 않는 새 주민 뽑기
        available_new = [
            name for name in ALL_VILLAGERS.keys()
            if name not in game_state["villagers"] and name != moving_villager
        ]
        if available_new:
            new_villager = random.choice(available_new)
            game_state["villagers"].append(new_villager)
            if "affinity" in game_state:
                game_state["affinity"][new_villager] = 1
            new_personality = ALL_VILLAGERS.get(new_villager, "친절함")
            print(f"\n🏡 새로운 주민이 이사 왔습니다!")
            print(f"✨ {new_villager} ({new_personality})님이 [{game_state['village_name']}] 마을에 새로 입주했어요!")
            print(f"💬 {new_villager}: {GREETINGS.get(new_personality, '안녕! 잘 부탁해~')}")
        else:
            print("\n📌 새로 이사 올 수 있는 후보 주민이 남아 있지 않습니다.")
    else:
        print(f"\n💛 {moving_villager}: \"정말요? 대표님 곁에 더 머물러도 된다니 너무 기뻐요!\"")
        print(f"🏡 {moving_villager}님이 [{game_state['village_name']}] 마을에 계속 남기로 했습니다.")


def save_village_folder():
    """종료 시 현재 마을 이름으로 폴더를 생성하고 마을 상태(JSON) 저장"""
    safe_village = "".join(
        c for c in game_state["village_name"] if c.isalnum() or c in (" ", "_", "-")
    ).strip()
    if not safe_village:
        safe_village = "이름없는마을"

    village_dir = os.path.join(SAVES_DIR, safe_village)
    os.makedirs(village_dir, exist_ok=True)

    save_path = os.path.join(village_dir, "village_data.json")
    with open(save_path, "w", encoding="utf-8") as f:
        json.dump(game_state, f, ensure_ascii=False, indent=2)

    print(f"📁 마을 폴더가 생성되고 저장되었습니다: {village_dir}")


def list_saved_villages():
    """saves 폴더 안의 저장된 다른 마을 목록 반환"""
    if not os.path.exists(SAVES_DIR):
        return []

    villages = []
    for folder_name in sorted(os.listdir(SAVES_DIR)):
        data_path = os.path.join(SAVES_DIR, folder_name, "village_data.json")
        if os.path.isfile(data_path):
            try:
                with open(data_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                villages.append((folder_name, data, data_path))
            except (json.JSONDecodeError, OSError):
                continue
    return villages


def talk_to_other_villager(target_data):
    """놀러 간 상대 마을의 주민들과 대화하기 (원본 친밀도는 변경하지 않음)"""
    other_villagers = target_data.get("villagers", [])
    target_village = target_data.get("village_name", "상대 마을")

    if not other_villagers:
        print(f"[{target_village}] 마을에는 아직 주민이 없습니다.")
        return

    print(f"\n🐾 [{target_village}] 마을의 주민 목록: {', '.join(other_villagers)}")
    target = input("누구와 대화할까요?: ").strip()

    if target not in other_villagers:
        print("해당 마을에 없는 주민입니다.")
        return

    personality = ALL_VILLAGERS.get(target, "친절함")
    extra_line = random.choice(EXTRA_DIALOGUES[personality])
    print(f"\n💬 {target} ({target_village} 주민): {GREETINGS[personality]}")
    print(f'💬 {target}: "{extra_line}"')

    msg = input(f"{game_state['player_name']}님이 할 말을 입력하세요: ").strip()
    if not msg:
        msg = "놀러 왔어! 반가워~"
    print(f'🗣️ {game_state["player_name"]}: "{msg}"')

    reply_template = TALK_REPLIES.get(
        personality, '"{msg}"라고 했구나! 놀러 와줘서 고마워~'
    )
    print(f"💬 {target}: " + reply_template.format(msg=msg))


def visit_activity():
    """다른 마을로 놀러가기(방명록 남기기, 상대 마을 주민 대화) 및 놀러오기"""
    saved = list_saved_villages()
    other_villages = [
        (folder, data, path)
        for folder, data, path in saved
        if data.get("village_name") != game_state["village_name"]
    ]

    if not other_villages:
        print(
            "\n✈️ 아직 함께 연결된 다른 마을 저장 폴더가 없습니다! (다른 사람의 마을 폴더를 saves/ 아래에 넣어 보세요.)"
        )
        return

    print("\n✈️ [연결 가능한 다른 마을 목록]")
    for idx, (_, data, _) in enumerate(other_villages, start=1):
        v_name = data.get("village_name", "이름없음")
        p_name = data.get("player_name", "대표")
        gb_count = len(data.get("guestbook", []))
        print(f"{idx}. [{v_name}] 마을 (대표: {p_name} | 방명록 {gb_count}개)")

    mode = input(
        "어떻게 할까요? (놀러가기: 내가 상대 마을 방문 / 놀러오기: 상대 플레이어를 내 마을로 초대): "
    ).strip()

    try:
        sel = int(input("마을 번호를 입력하세요: ").strip())
        if not (1 <= sel <= len(other_villages)):
            print("올바른 번호를 입력해주세요.")
            return
    except ValueError:
        print("숫자로 입력해주세요.")
        return

    _, target_data, target_path = other_villages[sel - 1]
    target_village = target_data.get("village_name", "상대 마을")
    guest_name = target_data.get("player_name", "방문객")

    if mode == "놀러가기":
        # 1. 방문객 목록에 내 이름 추가
        visitors = target_data.setdefault("visitors", [])
        if game_state["player_name"] not in visitors:
            visitors.append(game_state["player_name"])

        game_state["visiting_village"] = target_village
        print(
            f"\n🧳 [{game_state['player_name']}]님이 [{target_village}] 마을에 도착했습니다!"
        )

        # 2. 상대 마을에서 방명록 남기기 & 주민 대화 루프
        while True:
            print(f"\n--- 🏡 [{target_village}] 마을 방문 중 ---")
            print("[방문 활동: 방명록 / 주민대화 / 방명록보기 / 돌아가기]")
            sub_action = input("무엇을 할까요?: ").strip()

            if sub_action == "방명록":
                memo = input("남길 방명록 한마디를 입력하세요: ").strip()
                if memo:
                    entry = f"[{get_current_time_str()}] {game_state['player_name']}: {memo}"
                    target_data.setdefault("guestbook", []).append(entry)
                    print(f"📝 [{target_village}] 마을 방명록에 글을 남겼습니다!")
                else:
                    print("내용이 비어 있어 등록하지 않았습니다.")

            elif sub_action == "방명록보기":
                entries = target_data.get("guestbook", [])
                if not entries:
                    print("📭 아직 작성된 방명록이 없습니다.")
                else:
                    print(f"\n📖 [{target_village}] 마을 방명록")
                    for line in entries:
                        print(f"  - {line}")

            elif sub_action == "주민대화":
                talk_to_other_villager(target_data)

            elif sub_action == "돌아가기":
                # 상대 마을 JSON에 방문객 및 방명록 변경사항 저장
                with open(target_path, "w", encoding="utf-8") as f:
                    json.dump(target_data, f, ensure_ascii=False, indent=2)
                game_state["visiting_village"] = None
                print(f"🏠 [{game_state['village_name']}] 마을로 무사히 돌아왔습니다!")
                break
            else:
                print("방명록, 주민대화, 방명록보기, 돌아가기 중에서 입력해주세요.")

    elif mode == "놀러오기":
        if guest_name not in game_state["visitors"]:
            game_state["visitors"].append(guest_name)
        print(
            f"\n👋 [{target_village}] 마을의 [{guest_name}]님이 방문객으로 [{game_state['village_name']}] 마을에 놀러 왔습니다!"
        )
    else:
        print("'놀러가기' 또는 '놀러오기' 중 입력해주세요.")


def init_game():
    """게임 시작 초기 세팅 (저장된 마을 불러오기 또는 새 마을 시작)"""
    print("=" * 50)
    print("🌿 모여봐요 은정의 숲에 오신 것을 환영합니다! 🌿")
    print("=" * 50)

    saved = list_saved_villages()
    if saved:
        print("\n📂 [저장된 마을 목록]")
        for idx, (_, data, _) in enumerate(saved, start=1):
            v_name = data.get("village_name", "이름없음")
            p_name = data.get("player_name", "대표")
            bells = data.get("bells", 0)
            loan = data.get("loan", 0)
            print(
                f"{idx}. [{v_name}] 마을 (대표: {p_name} | 벨: {bells}벨 | 대출잔액: {loan}벨)"
            )

        load_choice = input(
            "\n저장된 마을을 불러와서 이어하시겠습니까? (예 / 아니오): "
        ).strip()
        if load_choice == "예":
            try:
                sel = int(input("불러올 마을 번호를 입력하세요: ").strip())
                if 1 <= sel <= len(saved):
                    _, loaded_data, _ = saved[sel - 1]
                    # 이전 버전에 없던 키가 있어도 안전하도록 기본값 유지하며 덮어쓰기
                    game_state.update(loaded_data)
                    game_state["visiting_village"] = None
                    print(
                        f"\n🏡 [{game_state['village_name']}] 마을 데이터를 성공적으로 불러왔습니다! "
                        f"대표 {game_state['player_name']}님, 다시 오신 것을 환영합니다!"
                    )
                    print(
                        f"💰 보유 벨: {game_state['bells']}벨 | 남은 대출금: {game_state['loan']}벨 | 현재 시간: {get_current_time_str()}"
                    )
                    return
                else:
                    print("올바른 번호가 아니어서 새 마을을 시작합니다.")
            except ValueError:
                print("숫자가 아니어서 새 마을을 시작합니다.")

    # 새 마을 시작
    game_state["village_name"] = input("마을 이름을 정해주세요: ").strip()
    game_state["player_name"] = input("마을 주인(당신)의 이름을 정해주세요: ").strip()

    print(
        f"\n[{game_state['village_name']}] 마을의 대표 {game_state['player_name']}님, 환영합니다!"
    )
    add_random_villagers(2)

    print("\n🦝 너굴: 안녕하신가, 구리! 이주 패키지로 멋진 집을 지어주겠다구리!")
    print(
        f"🦝 너굴: 집값 대출금은 총 {game_state['loan']}벨이다구리! 천천히 갚아나가면 된다구리!"
    )
    print(
        f"💰 현재 보유 벨: {game_state['bells']}벨 | 현재 시간: {get_current_time_str()}"
    )


def talk_activity():
    """주민 및 무파니와의 대화 활동"""
    current_villagers = ", ".join(game_state["villagers"])
    print(f"\n누구와 대화를 하고 싶나요? ({current_villagers} / 무파니)")
    target = input("이름 입력: ").strip()

    if target == "무파니":
        if game_state["time_index"] == 12:
            check_turnip_rot_on_week_rollover()

            today_price = random.randint(90, 110)
            print("\n🐗 무파니: " + DAISY_MAE_GREETING.format(price=today_price))
            max_bundles = game_state["bells"] // (today_price * 10)
            print(
                f"💡 현재 보유 벨({game_state['bells']}벨)로 최대 {max_bundles * 10}개({max_bundles}묶음)까지 살 수 있어요."
            )

            buy_choice = input("무를 구매하시겠습니까? (네 / 아니오): ").strip()
            if buy_choice == "네":
                try:
                    qty = int(
                        input(
                            "몇 개를 구매하시겠습니까? (10단위 숫자 입력, 예: 10, 20): "
                        )
                    )
                    if qty > 0 and qty % 10 == 0:
                        total_cost = qty * today_price
                        if game_state["bells"] >= total_cost:
                            game_state["bells"] -= total_cost
                            game_state["turnip_count"] += qty
                            game_state["turnip_prices"] = generate_turnip_graph(
                                today_price
                            )
                            print(
                                f"🐗 무파니: 고마워요! 무 {qty}개를 샀어요. (남은 벨: {game_state['bells']}벨)"
                            )
                            print(
                                "📊 이번 주(월 오전 ~ 토 오후) 12개 시점 무값 그래프가 생성되었습니다!"
                            )
                        else:
                            print("🐗 무파니: 앗, 벨이 부족한 것 같아요~")
                    else:
                        print("🐗 무파니: 무는 10개 단위로만 살 수 있어요~")
                except ValueError:
                    print("숫자로 정확히 입력해주세요.")
        else:
            print(
                "\n오늘은 무파니가 안왔습니다. (무파니는 일요일 오전에만 찾아옵니다!)"
            )
        return

    if target in game_state["villagers"]:
        personality = ALL_VILLAGERS[target]
        current_affinity = game_state["affinity"].get(target, "하")
        extra_line = random.choice(EXTRA_DIALOGUES[personality])

        print(
            f"\n💬 {target} (친밀도: {current_affinity} | 대화횟수: {game_state['talk_counts'].get(target, 0)}회): {GREETINGS[personality]}"
        )
        print(f'💬 {target}: "{extra_line}"')

        print("\n[나에게 할 수 있는 선택지]")
        print("A. 직접 말 걸기")
        if current_affinity == "상":
            print("B. 선물 주기 ('이거 가질래?')")
        print("C. 기분 좋게 작별 인사하기")

        valid_choices = ["A", "B", "C"] if current_affinity == "상" else ["A", "C"]
        choice = input(f"선택 ({' / '.join(valid_choices)}): ").strip().upper()

        if choice == "A":
            player_message = input(
                f"{game_state['player_name']}님이 할 말을 입력하세요: "
            ).strip()
            if not player_message:
                player_message = "안녕!"
            print(f"🗣️ {game_state['player_name']}: \"{player_message}\"")
            reply_template = TALK_REPLIES.get(
                personality, '"{msg}"라고 했구나! 고마워~'
            )
            print(f"💬 {target}: " + reply_template.format(msg=player_message))
            update_affinity_after_talk(target)

        elif choice == "B" and current_affinity == "상":
            if not game_state["inventory"]:
                print(
                    "🎒 인벤토리에 줄 수 있는 선물이 없습니다! 상점에서 물건을 사거나 채집을 해보세요."
                )
            else:
                print(f"🎒 현재 인벤토리: {game_state['inventory']}")
                gift = input("어떤 선물을 줄까요?: ").strip()
                if gift in game_state["inventory"]:
                    gift_price = ITEMS.get(gift, 0)
                    game_state["inventory"].remove(gift)
                    print(
                        f"🎁 {game_state['player_name']}: 이거 가질래? ({gift} 전달 완료!)"
                    )
                    print(
                        f"💖 {target}: 우와, 정말 나 주는 거야?! 너무 고마워, 소중히 간직할게!"
                    )

                    if gift_price >= 1000:
                        return_gift = random.choice(HIGH_VALUE_RETURN_GIFTS)
                        game_state["inventory"].append(return_gift)
                        print(
                            f"🎀 {target}: 이렇게 근사한 선물({gift_price}벨)을 주다니 감동이야! 답례로 [{return_gift}]을(를) 줄게!"
                        )
                        print(f"🎒 인벤토리에 [{return_gift}]이(가) 추가되었습니다!")
                else:
                    print("인벤토리에 없는 물건입니다.")

        elif choice == "C":
            print(f"🗣️ {game_state['player_name']}: {RESPONSE_C}")
            update_affinity_after_talk(target)

        else:
            print("선택할 수 없는 항목입니다.")
    else:
        print("우리 마을에 없는 주민입니다.")


def catch_one(category):
    """선택한 카테고리(곤충, 물고기, 해산물)에서 1마리 채집"""
    if category == "곤충":
        caught = random.choice(list(INSECTS.keys()))
        print(f"🦋 앗! 잠자리채로 [{caught}]을(를) 잡았다!")
        game_state["inventory"].append(caught)
    elif category == "물고기":
        caught = random.choice(list(FISH.keys()))
        print(f"🎣 낚싯대를 당겨 [{caught}]을(를) 낚았다!")
        game_state["inventory"].append(caught)
    elif category == "해산물":
        caught = random.choice(list(SEA_CREATURES.keys()))
        print(f"🤿 잠수해서 [{caught}]을(를) 잡았다!")
        game_state["inventory"].append(caught)


def gather_activity():
    """곤충, 물고기, 해산물 채집 활동 (연속 채집 지원)"""
    print("\n어떤 채집을 하시겠습니까? (곤충, 물고기, 해산물)")
    category = input("선택: ").strip()

    if category not in ["곤충", "물고기", "해산물"]:
        print("올바른 채집 종류(곤충, 물고기, 해산물)를 입력해주세요.")
        return

    while True:
        catch_one(category)
        cont = input(f"{category} 채집을 이어나가시겠습니까? (예 / 아니오): ").strip()
        if cont != "예":
            print(f"{category} 채집을 마칩니다.")
            break


def get_item_sell_price(item_name):
    """아이템의 판매 가격 조회 (채집물은 원가, 상점 물품은 50%)"""
    if item_name in INSECTS:
        return INSECTS[item_name]
    if item_name in FISH:
        return FISH[item_name]
    if item_name in SEA_CREATURES:
        return SEA_CREATURES[item_name]
    if item_name in ITEMS:
        return ITEMS[item_name] // 2
    return 0


def print_turnip_chart():
    """12개 시점 무 주식 그래프 출력"""
    if not game_state["turnip_prices"]:
        print(
            "🦝 콩돌&밤돌: 아직 무값이 정해지지 않았습니다구리! (일요일 오전에 무파니에게 무를 구매해보세요!)"
        )
        return

    print("\n📈 [일주일 12개 시점 무 주식 시세 그래프]")
    for idx, price in enumerate(game_state["turnip_prices"]):
        day = DAYS[idx // 2]
        period = TIMES[idx % 2]
        marker = " ◀ 현재 시점" if idx == game_state["time_index"] else ""
        bar = "■" * max(1, price // 15)
        print(f"{day} {period}: {price:3d}벨 | {bar}{marker}")


def nook_shop_activity():
    """너굴상점 판매, 구매, 무값확인 및 연속 이용 루프"""
    while True:
        print(
            "\n🦝 콩돌&밤돌: 어서오세요, 너굴상점입니다구리! 무엇을 도와드릴까요? (판매 / 구매 / 무값확인)"
        )
        action = input("선택: ").strip()

        if action == "판매":
            current_turnip_price = get_current_turnip_price()
            sell_options = list(game_state["inventory"])
            if game_state["turnip_count"] > 0 and current_turnip_price is not None:
                sell_options.append(
                    f"무({game_state['turnip_count']}개, 개당 {current_turnip_price}벨)"
                )

            if not sell_options:
                print("🦝 콩돌&밤돌: 판매할 수 있는 물건이 인벤토리에 없습니다구리!")
            else:
                items_str = ", ".join(sell_options)
                print(f"무엇을 판매하시겠습니까? ({items_str}) [전체 판매: 모두]")
                sell_target = input("판매할 물건 이름 (또는 '모두'): ").strip()

                if sell_target == "모두":
                    total_earned = sum(
                        get_item_sell_price(item) for item in game_state["inventory"]
                    )
                    sold_count = len(game_state["inventory"])
                    game_state["inventory"].clear()

                    turnip_earned = 0
                    sold_turnips = 0
                    if (
                        game_state["turnip_count"] > 0
                        and current_turnip_price is not None
                    ):
                        sold_turnips = game_state["turnip_count"]
                        turnip_earned = sold_turnips * current_turnip_price
                        game_state["turnip_count"] = 0

                    grand_total = total_earned + turnip_earned
                    game_state["bells"] += grand_total
                    print(
                        f"💰 물건 {sold_count}개 및 무 {sold_turnips}개를 모두 판매하여 {grand_total}벨을 벌었습니다! "
                        f"(현재 보유 벨: {game_state['bells']}벨)"
                    )

                elif sell_target == "무":
                    if game_state["turnip_count"] <= 0:
                        print("🦝 콩돌&밤돌: 가지고 계신 무가 없습니다구리!")
                    elif current_turnip_price is None:
                        print(
                            "🦝 콩돌&밤돌: 오늘은 무를 매입하지 않는 날입니다구리! (월요일 오전 ~ 토요일 오후 판매 가능)"
                        )
                    else:
                        earned = game_state["turnip_count"] * current_turnip_price
                        count = game_state["turnip_count"]
                        game_state["turnip_count"] = 0
                        game_state["bells"] += earned
                        print(
                            f"💰 무 {count}개를 개당 {current_turnip_price}벨에 판매하여 {earned}벨을 벌었습니다! (현재 보유 벨: {game_state['bells']}벨)"
                        )

                elif sell_target in game_state["inventory"]:
                    price = get_item_sell_price(sell_target)
                    game_state["inventory"].remove(sell_target)
                    game_state["bells"] += price
                    print(
                        f"💰 [{sell_target}]을(를) {price}벨에 판매했습니다! (현재 보유 벨: {game_state['bells']}벨)"
                    )
                else:
                    print("인벤토리에 해당 물건이 없습니다.")

        elif action == "구매":
            print("\n[너굴상점 판매 목록]")
            for item, price in ITEMS.items():
                print(f"- {item}: {price}벨")

            buy_target = input("\n구매할 물건 이름을 입력하세요: ").strip()
            if buy_target in ITEMS:
                price = ITEMS[buy_target]
                if game_state["bells"] >= price:
                    game_state["bells"] -= price
                    game_state["inventory"].append(buy_target)
                    print(
                        f"🛍️ [{buy_target}]을(를) 구매하여 인벤토리에 넣었습니다! (남은 벨: {game_state['bells']}벨)"
                    )
                else:
                    print("🦝 콩돌&밤돌: 손님, 벨이 부족합니다구리!")
            else:
                print("상점에 없는 물건입니다.")

        elif action == "무값확인":
            print_turnip_chart()

        else:
            print("올바른 메뉴(판매, 구매, 무값확인)를 선택해주세요.")

        more = input("다른거 또 필요하신거 있으신가요? (예 / 아니오): ").strip()
        if more != "예":
            print("🦝 콩돌&밤돌: 또 놀러오세요구리!")
            break


def repay_loan_activity():
    """대출 상환 및 조건 달성 시 주민 추가 로직"""
    if game_state["loan"] <= 0:
        print("\n🎉 이미 모든 대출금을 다 갚으셨습니다!")
        return

    print(
        f"\n🏦 현재 남은 대출금: {game_state['loan']}벨 | 보유 벨: {game_state['bells']}벨"
    )
    try:
        amount = int(input("얼마를 상환하시겠습니까?: "))
        if amount <= 0 or amount > game_state["bells"]:
            print("보유한 벨 범위 내에서 올바른 금액을 입력해주세요.")
            return

        pay = min(amount, game_state["loan"])
        game_state["bells"] -= pay
        game_state["loan"] -= pay
        print(f"💸 {pay}벨을 상환했습니다! 남은 대출금: {game_state['loan']}벨")

        if game_state["loan"] <= 750000 and not game_state["quarter_reward_given"]:
            game_state["quarter_reward_given"] = True
            print("\n🎊 축하합니다! 대출금의 1/4을 상환하여 마을이 발전했습니다!")
            add_random_villagers(3)

        if game_state["loan"] == 0 and not game_state["full_reward_given"]:
            game_state["full_reward_given"] = True
            print("\n🏆 대단합니다! 모든 대출금을 완납하셨습니다!")
            add_random_villagers(5)

    except ValueError:
        print("숫자만 입력해주세요.")


# ==========================================
# 3. 메인 게임 루프
# ==========================================
def main():
    init_game()

    while True:
        print("\n" + "-" * 50)
        visit_info = (
            f" | ✈️ 방문 중: {game_state['visiting_village']}"
            if game_state.get("visiting_village")
            else ""
        )
        visitor_info = (
            f" | 👋 방문객: {', '.join(game_state['visitors'])}"
            if game_state.get("visitors")
            else ""
        )
        print(
            f"🕒 시간: {get_current_time_str()} | 💰 벨: {game_state['bells']}벨 | 🏦 대출잔액: {game_state['loan']}벨{visit_info}{visitor_info}"
        )
        print(
            f"🎒 인벤토리: {game_state['inventory']} (보유 무: {game_state['turnip_count']}개)"
        )
        print(
            "[선택 가능 활동: 대화 / 채집 / 너굴상점 / 대출상환 / 놀러가기 / 저장하기 / 종료]"
        )

        activity = input("이제 어떤 활동을 즐기고 싶어?: ").strip()

        if activity == "대화":
            talk_activity()
        elif activity == "채집":
            gather_activity()
        elif activity == "너굴상점":
            nook_shop_activity()
        elif activity == "대출상환":
            repay_loan_activity()
        elif activity == "놀러가기":
            visit_activity()
        elif activity == "저장하기":
            advance_time()
        elif activity == "종료":
            save_village_folder()
            print(
                f"\n👋 [{game_state['village_name']}] 마을에서의 힐링 라이프를 종료합니다. 안녕히 가세요!"
            )
            break
        else:
            print(
                "안내된 활동(대화, 채집, 너굴상점, 대출상환, 놀러가기, 저장하기, 종료) 중에서 입력해주세요."
            )


if __name__ == "__main__":
    main()
