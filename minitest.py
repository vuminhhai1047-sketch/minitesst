
students =[
    {'id' : 'H001' , 'full_name' : 'Vũ Minh Hải' , 'math_score' : 9 , 'physics_score' : 9 , 'chemistry_score' : 9 , 'average' : 9 , 'rank' : 'Giỏi'},
    {'id' : 'H002' , 'full_name' : 'NHT' , 'math_score' : 10 , 'physics_score' : 10 , 'chemistry_score' : 10 , 'average' : 10 , 'rank' : 'Giỏi'},
]


def display_students(students):
    if not students:
        print('Danh sách sinh viên trống')
    else:
        print('========DANH SÁCH ĐIỂM SINH VIÊN=========')
        print(f'{'Mã sinh viên' :<10} | {'Họ và Tên' :<20} | {'Điểm Toán' :<5} | {'Điểm Lý' :<5} | {'Điểm Hóa' :<5} | {'Điểm trung bình' :<5} | {'Xếp loại' :<10}')
        for index , values in enumerate(students , start = 1):
            print(f'{values['id'] :<12} | {values['full_name'] :<20} | {values['math_score'] :<9} | {values['physics_score'] :<8} | {values['chemistry_score'] :<7} | {values['average'] :<14} | {values['rank'] :<5}')

def check_id(students , input_id):
    for index , values in enumerate(students , start = 1):
        if input_id == values['id']:
            return index
    return -1

def check_score(students , score_input):
    for index , values in enumerate(students , start = 1 ):
        if score_input < 0 or score_input > 10:
            return index
    return -1 

def check_average(ave):
    if ave < 5:
        return 'Yếu'
    elif 5 <= ave < 7:
        return 'Trung bình'
    elif 7 <= ave < 8:
        return 'Khá'
    else:
        return 'Giỏi'

def add_students(students):
    while True:
        id_input = input('Nhập mã sinh viên: ')
        if not id_input:
            print('Mã sinh viên không hợp lệ')
        elif check_id(students , id_input) != -1:
            print('Mã sinh viên đã tồn tại - Xin vui lòng nhập lại')
        else:
            break
    while True:
        name_input = input('Nhập họ và tên:')
        if not name_input:
            print('Họ và tên không hợp lệ - Xin vui lòng nhập lại')
        else:
            break
    while True:
        try: 
            math_input = float(input('Nhập điểm toán:'))
            if check_score(students , math_input) != -1:
                print('Điểm số của bạn không hợp lệ - Xin vui lòng nhập lại')
            else:
                break 
        except ValueError:
            print('Bạn đang nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
    while True:
        try:
            physics_input = float(input('Nhập điểm lý:'))
            if check_score(students , physics_input) != -1:
                print('Điểm số của bạn không hợp lệ - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn đang nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
    while True:
        try:
            chemistry_input = float(input('Nhập điểm hóa:'))
            if check_score(students, chemistry_input) != -1:
                print('Điểm số của bạn không hợp lệ - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn đang nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
    average_input = (math_input + physics_input + chemistry_input) / 3
    ranks = check_average(average_input)
    new_students = {
        'id' : id_input,
        'full_name' : name_input,
        'math_score' : math_input,
        'physics_score' : physics_input,
        'chemistry_score' : chemistry_input,
        'average' : average_input,
        'rank' : ranks
    }
    students.append(new_students)
    print('Đã thêm thành công sinh viên mới')


def update_score(students):
    while True:
            id_update = input('Nhập mã sinh viên cần update:')
            if check_id(students , id_update) != -1:
                for index , values in enumerate(students , start = 1 ):
                    while True:
                        try: 
                            math_input = float(input('Nhập điểm toán:'))
                            if check_score(students , math_input) != -1:
                                print('Điểm số của bạn không hợp lệ - Xin vui lòng nhập lại')
                            else:
                                values['math_score'] = math_input
                                break 
                        except ValueError:
                            print('Bạn đang nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
                    while True:
                        try:
                            physics_input = float(input('Nhập điểm lý:'))
                            if check_score(students , physics_input) != -1:
                                print('Điểm số của bạn không hợp lệ - Xin vui lòng nhập lại')
                            else:
                                values['physics_score'] = physics_input
                                break
                        except ValueError:
                            print('Bạn đang nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
                    while True:
                        try:
                            chemistry_input = float(input('Nhập điểm hóa:'))
                            if check_score(students, chemistry_input) != -1:
                                print('Điểm số của bạn không hợp lệ - Xin vui lòng nhập lại')
                            else:
                                values['chemistry_score'] = chemistry_input
                                break
                        except ValueError:
                            print('Bạn đang nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
                    average_input = (math_input + physics_input + chemistry_input) / 3
                    values['average'] = average_input
                    ranks = check_average(average_input)
                    values['rank'] = ranks
                    break
                print('Đã cập nhật dữ liệu thành công')
                break
            else:
                print('Mã sinh viên không có trong kho - Xin vui lòng nhập lại')





while True:
    print('''
        =================================================
        1. Hiển thị danh sách sinh viên
        2. Tiếp nhận sinh viên
        3. Cập nhật kết quả học tập
        4. Xóa sinh viên
        5. Tìm kiếm sinh viên
        6. Thống kê điểm TB
        7. Phân loại học lực
        8. Thoát chương trình
    ''')
    while True:
        try: 
            choice = int(input("Nhập chức năng:"))
            if choice < 1 or choice > 8:
                print('Lỗi cú pháp - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn nhập sai kiểu dữ liệu - Xin vui lòng nhập lại')
    match choice:
        case 1:
            display_students(students)
        case 2:
            add_students(students)
        case 3:
            update_score(students)
        case 4:
            delete_students(students)
        case 5:
            print()
        case 6:
            print()
        case 7:
            print()
        case 8:
            print('Thoát chương trình - Hẹn gặp lại')
            break
        case _:
            print('[LỖI] - Xin vui lòng nhập lại chức năng theo như yêu cầu')