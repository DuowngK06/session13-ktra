parking_lot = []

while True:
    print('''
======= Quản Lý Bãi Xe - SMART PARKING  =========      
1. Thêm xe mới vào bãi
2. Hiển thị danh sách xe trong bãi 
3. Tìm kiếm xe theo mã (id)             
4. Xóa xe khỏi bãi (khi xe ra)
5. Thoát chương trình
''') 
    choice = input('Lựa chọn của bạn (1 - 5): ')
    if choice == '1':
        print('\n--- THÊM XE MỚI VÀO BÃI ---')
        if len(parking_lot) == 0:
            vehicle_id = 1
        else:
            max_id = 0
            for vehicle in parking_lot:
                if vehicle['id'] > max_id:
                    max_id = vehicle['id']
            vehicle_id = max_id + 1
        
        print(f"Mã xe (ID) tự động tạo: {vehicle_id}")
        
        
        while True:
            owner = input('Nhập tên chủ xe: ').strip()
            if owner != "":
                break
            print('Tên chủ xe không được để trống! Vui lòng nhập lại.')
            
     
        while True:
            vehicle_type = input('Nhập loại xe: ').strip()
            if vehicle_type != "":
                break
            print('Loại xe không được để trống! Vui lòng nhập lại.')
        
      
        new_vehicle = {
            "id": vehicle_id,
            "type": vehicle_type,
            "owner": owner
        }
        parking_lot.append(new_vehicle)
        print('Đã thêm xe mới vào bãi thành công!')
        
    elif choice == '2':
        print('\n--- DANH SÁCH XE TRONG BÃI ---')
        if len(parking_lot) == 0:
            print('Bãi xe hiện đang trống!')
        else:
           
            print("-" * 55)
            print(f"| {'ID':<5} | {'Loại xe':<18} | {'Chủ xe':<22} |")
            print("-" * 55)
            for vehicle in parking_lot:
                print(f"| {vehicle['id']:<5} | {vehicle['type']:<18} | {vehicle['owner']:<22} |")
            print("-" * 55)
                
    elif choice == '3':
        print('\n--- TÌM KIẾM XE THEO MÃ (ID) ---')
        search_input = input('Nhập ID xe cần tìm: ').strip()
        if search_input.isdigit():
            search_id = int(search_input)
            found_vehicle = None
            for vehicle in parking_lot:
                if vehicle['id'] == search_id:
                    found_vehicle = vehicle
                    break
            
            if found_vehicle is not None:
                print(f"Tìm thấy xe: {found_vehicle}")
            else:
                print(f"Không tìm thấy xe có ID {search_id}!")
        else:
            print(f"Không tìm thấy xe có ID {search_input}!")
            
    elif choice == '4':
        print('\n--- XÓA XE KHỎI BÃI ---')
        search_input = input('Nhập ID xe cần xóa: ').strip()
        
        if search_input.isdigit():
            search_id = int(search_input)
            found_index = -1
        
            for i in range(len(parking_lot)):
                if parking_lot[i]['id'] == search_id:
                    found_index = i
                    break
            
            if found_index != -1:
                removed_vehicle = parking_lot.pop(found_index)
                print(f"Đã xóa xe thành công: {removed_vehicle}")
            else:
                print(f"Không tìm thấy xe có ID {search_id}!")
        else:
            print(f"Không tìm thấy xe có ID {search_input}!")
             
    elif choice == '5':
        print('Đang thoát chương trình... Tạm biệt!')
        break
        
    else:
        print('Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 5!')
