"""
    (1) Phân tích lỗi Code Review
    1. Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện Polymorphism như thế nào?

    Đây là tính đa hình (Polymorphism) vì hệ thống không cần biết chính xác object bên trong danh sách là Mage hay Assassin.

    Ví dụ:

    for hero in team_heroes:
        hero.use_ultimate()

    Python chỉ quan tâm rằng object đó có tồn tại method:

    use_ultimate()

    Mỗi class tự xử lý hành vi riêng:

    Mage gọi:
    use_ultimate()
    => "🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!"
    Assassin gọi:
    use_ultimate()
    => "🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!"

    Cùng một lời gọi:

    hero.use_ultimate()

    nhưng kết quả khác nhau tùy object → đó chính là đa hình.

    2. Vì sao Assassin vẫn tạo được object? Khi nào game bị crash?

    Code cũ:

    class Hero:
        def use_ultimate(self):
            raise NotImplementedError()

    Hero chỉ là class bình thường, Python không biết nó là khuôn mẫu bắt buộc.

    Vì vậy:

    team_heroes = [Mage(), Assassin()]

    vẫn chạy bình thường.

    Python thấy:

    Assassin()

    → hợp lệ.

    Nhưng đến lúc giao tranh:

    for hero in team_heroes:
        hero.use_ultimate()

    Lần lượt:

    Mage:
    hero.use_ultimate()

    chạy:

    🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!
    Assassin:

    Assassin không có:

    use_ultimate()

    nên Python tìm lên class cha:

    Hero.use_ultimate()

    và chạy:

    raise NotImplementedError()

    → Crash.

    Tại sao lỗi muộn là thảm họa?

    Vì lỗi chỉ xuất hiện khi người chơi đang combat.

    Quy trình:

    Loading game
        |
        |
    Assassin được tạo thành công ❌
        |
        |
    Người chơi vào trận
        |
        |
    Combat bắt đầu
        |
        |
    Gọi ultimate
        |
        |
    Crash game

    Hậu quả:

    Người chơi đang chơi thì bị văng game.
    Server phải xử lý lỗi runtime.
    Khó debug vì lỗi xảy ra rất xa nơi viết code sai.
    Có thể ảnh hưởng toàn bộ trận đấu.

    Đây là vi phạm nguyên tắc Fail Fast.

    3. Dùng ABC + @abstractmethod thì lỗi xảy ra lúc nào?

    Khi dùng:

    from abc import ABC, abstractmethod

    và:

    class Hero(ABC):

        @abstractmethod
        def use_ultimate(self):
            pass

    Python sẽ bắt buộc class con phải override.

    Nếu Assassin vẫn:

    class Assassin(Hero):

        def stealth_kill(self):
            pass

    thì:

    Assassin()

    sẽ lỗi ngay.

    Ví dụ:

    TypeError:
    Can't instantiate abstract class Assassin
    with abstract method use_ultimate

    Tức là lỗi xảy ra lúc:

    team_heroes = [Mage(), Assassin()]

    khi loading trận đấu.

    Không đợi đến combat.

    4. Fail Fast thể hiện như thế nào?

    ABC giúp phát hiện lỗi ngay khi tạo object.

    Trước:

    Sai code
    |
    |
    Loading OK
    |
    |
    Combat crash

    Sau ABC:

    Sai code
    |
    |
    Loading phát hiện ngay
    |
    |
    Sửa lỗi trước khi game chạy

    Lợi ích:

    Developer biết lỗi sớm.
    Không để bug lọt vào production.
    Kiến trúc game an toàn hơn.
    Ép mọi Hero phải có ultimate.
"""
from abc import ABC, abstractmethod


# Lớp cha Abstract
class Hero(ABC):

    @abstractmethod
    def use_ultimate(self):
        pass



# Lớp Mage
class Mage(Hero):

    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")



# Lớp Assassin
class Assassin(Hero):

    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")



# --- LOAD GAME ---
print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [
    Mage(),
    Assassin()
]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng…")


# --- COMBAT ---
print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()