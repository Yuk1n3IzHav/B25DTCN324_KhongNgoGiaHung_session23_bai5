import random

from utils.player_utils import find_player


def open_treasure_chest(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    rewards = [
        "Potion",
        "Iron Sword",
        "Magic Scroll",
        "100 Gold",
        "Mana Stone"
    ]

    player_id = input(
        "Nhập mã người chơi mở rương: "
    )

    index = find_player(records, player_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    reward = random.choice(rewards)

    print(
        f">> Người chơi {records[index]['name']} đã mở rương!"
    )

    print(
        f">> Phần thưởng nhận được: {reward}"
    )

    if reward == "100 Gold":
        records[index]["gold"] += 100
        print(">> Đã cộng 100 vàng.")
    else:
        records[index]["inventory"].append(reward)
        print(
            f">> Đã thêm {reward} vào túi đồ."
        )


def buy_item(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    shop_items = {
        "Potion": 50,
        "Iron Sword": 200,
        "Magic Book": 300,
        "Mana Stone": 150
    }

    player_id = input(
        "Nhập mã người chơi: "
    )

    index = find_player(records, player_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    item = input(
        "Nhập tên vật phẩm muốn mua: "
    ).strip()

    if item not in shop_items:
        print(
            "Vật phẩm không tồn tại trong cửa hàng!"
        )
        return

    price = shop_items[item]

    if records[index]["gold"] < price:
        print(
            "Không đủ vàng để mua vật phẩm này!"
        )
        return

    records[index]["gold"] -= price
    records[index]["inventory"].append(item)

    print(f">> Mua thành công {item}!")
    print(
        f">> Số vàng còn lại: "
        f"{records[index]['gold']}"
    )