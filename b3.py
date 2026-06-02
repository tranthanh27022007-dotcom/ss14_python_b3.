students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Tran Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    },
]
def display_students():
    print("Danh sach hoc vien:")
    for student in students:
        print(f"Ma hoc vien: {student['student_id']}, Ten: {student['name']}, Toan: {student['math_score']}, Anh: {student['english_score']}")

def add_student():
        student_id = input("Nhap ma hoc vien: ")
        name = input("Nhap ten hoc vien: ")
        math_score = float(input("Nhap diem toan: "))
        english_score = float(input("Nhap diem anh: "))
        new_student = {
            "student_id": student_id,
            "name": name,
            "math_score": math_score,
            "english_score": english_score
        }
        students.append(new_student)
        print("Da them hoc vien moi thanh cong!")

def update_std():
    student_id = input("Nhap ma hoc vien can cap nhat diem: ")
    for student in students:
        if student['student_id'] == student_id:
            math_score = float(input("Nhap diem toan moi: "))
            english_score = float(input("Nhap diem anh moi: "))
            student['math_score'] = math_score
            student['english_score'] = english_score
            print("Da cap nhat diem thi thanh cong!")
            return
    print("Khong tim thay hoc vien voi ma da nhap.")

def evaluate_students():
    print("Danh gia hoc luc cua hoc vien:")
    for student in students:
        avg_score = (student['math_score'] + student['english_score']) / 2
        if avg_score >= 9:
            rating = "Xuat sac"
        elif avg_score >= 8:
            rating = "Gioi"
        elif avg_score >= 6.5:
            rating = "Kha"
        elif avg_score >= 5:
            rating = "Trung binh"
        else:
            rating = "Yeu"
        print(f"Ma hoc vien: {student['student_id']}, Ten: {student['name']}, Hoc luc: {rating}")
while True:
    print(""" 
== HE THONG QUAN LY DIEM THI RIKKEI ACADEMY
1. Hien thị danh sach học vien
2. Them học vien mới
3. Cập nhật điem thi theo mã học vien
4. Đanh gia học luc cua toan bo học vien
5. Thoát chương trình
 """)
    choice = input("Nhap lua chon cua ban: ")
    
    if choice == '1':
        display_students()
    elif choice == '2':
        add_student()
    elif choice == '3':
        update_std()
    elif choice == '4':
        evaluate_students()
    elif choice == '5':
        print("Thoat khoi chuong trinh.")
        break
    else:
        print("Lua chon khong hop le. Vui long chon lai.")