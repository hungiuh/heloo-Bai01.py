student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

""" 
    pHAN TÍCH CODE 
    LÝ DO LÀ  KHI DÙNG STRIP VỚI TITLE CŨNG NHƯ UPPER VỚI LOWER NÓ KHÔNG SỬA TRỰC TIẾP MÀ TẠO RA BẢN SAO NÊN KHI IN RA THÌ VẪN SẼ
    NHƯ CŨ
    
    VIẾT LẠI SOURCE 
    + SỬA LẠI BẰNG CÁCH GÁN LẠI CHO BIẾN     
    
"""

print()

print("== sửa == \n")

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

new_name = student_name.strip().title()

new_code = student_code.strip().upper()

new_email = email.strip().lower()

print("Họ tên:", new_name)
print("Mã học viên:", new_code)
print("Email:", new_email)