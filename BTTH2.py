# Khởi tạo danh sách phát nhạc trống ban đầu
playlist = []

while True:
    # HIỂN THỊ MENU CHÍNH
    print("\n" + "="*20 + " PLAYLIST MANAGER " + "="*20)
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=" * 58)
    
    # Bẫy 4: Kiểm tra nhập lựa chọn menu chính
    try:
        main_choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        continue

    # CHỨC NĂNG 1: THÊM BÀI HÁT
    if main_choice == 1:
        print("\n--- CHỌN CÁCH THÊM BÀI HÁT ---")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí bất kỳ")
        
        try:
            sub_choice = int(input("Nhập lựa chọn (1-2): "))
            if sub_choice not in [1, 2]:
                print("❌ Lựa chọn không hợp lệ!")
                continue
        except ValueError:
            print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
            
        song_name = input("Nhập tên bài hát: ").strip()
        if not song_name:
            print("❌ Tên bài hát không được để trống!")
            continue

        if sub_choice == 1:
            playlist.append(song_name)
            print(f"🎵 Đã thêm thành công '{song_name}' vào cuối danh sách.")
            print(f"📊 Số lượng bài hát hiện tại: {len(playlist)}")
            
        elif sub_choice == 2:
            try:
                # Người dùng nhập vị trí theo dạng STT (1, 2, 3...)
                position = int(input(f"Nhập số thứ tự muốn chèn (1 đến {len(playlist) + 1}): "))
                # Bẫy 3: Kiểm tra vị trí hợp lệ
                if position < 1 or position > len(playlist) + 1:
                    print("❌ Vị trí không hợp lệ.")
                    continue
                
                # Chuyển đổi từ STT người dùng sang index của Python (index = STT - 1)
                playlist.insert(position - 1, song_name)
                print(f"🎵 Đã chèn thành công '{song_name}' vào vị trí số {position}.")
                print(f"📊 Số lượng bài hát hiện tại: {len(playlist)}")
            except ValueError:
                print("❌ Vị trí không hợp lệ, vui lòng nhập số nguyên.")

    # KIỂM TRA BẪY 1: Thao tác trên danh sách trống cho chức năng 2, 3, 4
    elif main_choice in [2, 3, 4]:
        if len(playlist) == 0:
            print("❌ Danh sách phát hiện đang trống!")
            continue

        # CHỨC NĂNG 2: XEM DANH SÁCH PHÁT
        if main_choice == 2:
            print("\n" + "-"*15 + " DANH SÁCH PHÁT NHẠC " + "-"*15)
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")
            print("-" * 51)

        # CHỨC NĂNG 3: XÓA BÀI HÁT
        elif main_choice == 3:
            print("\n--- CHỌN PHƯƠNG THỨC XÓA ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            
            try:
                sub_choice = int(input("Nhập lựa chọn (1-2): "))
                if sub_choice not in [1, 2]:
                    print("❌ Lựa chọn không hợp lệ!")
                    continue
            except ValueError:
                print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue

            if sub_choice == 1:
                del_name = input("Nhập tên bài hát cần xóa: ").strip()
                # Bẫy 2: Xóa không phân biệt hoa thường
                found = False
                for song in playlist:
                    if song.lower() == del_name.lower():
                        playlist.remove(song)
                        print(f"🗑️ Đã xóa bài hát [{song}] khỏi danh sách.")
                        found = True
                        break # Chỉ xóa bài đầu tiên tìm thấy
                
                if not found:
                    print("❌ Không tìm thấy bài hát trong danh sách phát.")
                    
            elif sub_choice == 2:
                try:
                    del_stt = int(input(f"Nhập số thứ tự bài hát cần xóa (1 đến {len(playlist)}): "))
                    # Bẫy 3: Kiểm tra chỉ số vượt giới hạn khi xóa
                    if del_stt < 1 or del_stt > len(playlist):
                        print("❌ Vị trí không hợp lệ.")
                        continue
                        
                    # Tiến hành xóa bằng pop() theo index
                    removed_song = playlist.pop(del_stt - 1)
                    print(f"🗑️ Đã xóa bài hát [{removed_song}] khỏi danh sách.")
                except ValueError:
                    print("❌ Vị trí không hợp lệ, vui lòng nhập số nguyên.")

        # CHỨC NĂNG 4: SẮP XẾP VÀ TRÍCH XUẤT
        elif main_choice == 4:
            print("\n--- SẮP XẾP / TRÍCH XUẤT ---")
            print("1. Sắp xếp danh sách theo bảng chữ cái (A-Z)")
            print("2. Nghe thử 3 bài hát đầu tiên")
            
            try:
                sub_choice = int(input("Nhập lựa chọn (1-2): "))
                if sub_choice not in [1, 2]:
                    print("❌ Lựa chọn không hợp lệ!")
                    continue
            except ValueError:
                print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue

            if sub_choice == 1:
                playlist.sort()
                print("🔀 Đã sắp xếp lại playlist theo bảng chữ cái thành công!")
                
            elif sub_choice == 2:
                print("\n🎧 Nghe thử 3 bài hát đầu tiên:")
                # Trích xuất sử dụng List Slicing
                sample_songs = playlist[:3]
                for index, song in enumerate(sample_songs, start=1):
                    print(f"  {index}. {song}")

    # CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH
    elif main_choice == 5:
        print("\n👋 Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break