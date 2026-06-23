from tabulate import tabulate
class Salesperson:
    def __init__(self, id, name, base_salary, sales_amount, commission_rate ):
        self.id = id
        self.name = name
        self.base_salary = base_salary
        self.sales_amount = sales_amount 
        self.commission_rate = commission_rate
        self.commission_amount = self.calculate_commission()
        self.total_income  = self.calculate_income()
        self.income_type  = self.classify_income()
        
    
    def calculate_commission(self):
        self.commission_amount = self.sales_amount * self.commission_rate / 100
        return round(self.commission_amount, 2)
    
    def calculate_income(self):
        self.total_income = self.base_salary + self.commission_amount
        return self.total_income
    
    def classify_income(self):
        if self.total_income < 8000000:
            return 'Thấp'
        elif self.total_income < 15000000:
            return 'Trung bình'
        elif self.total_income < 30000000:
            return 'Khá'
        else:
            return 'Xuất sắc'
            
class SalespersonManager:
    def __init__(self):
        self.salespersons = []
    
    
    '''
Chức năng 2. Thêm nhân viên bán hàng mới (20 điểm)
Người dùng nhập:
Mã nhân viên
Họ tên nhân viên
Lương cứng
Doanh số bán hàng
Tỷ lệ hoa hồng
    '''
    def find_index_by_id(self, id):
        for index, emp in enumerate(self.salespersons):
            if emp.id == id:
                return index
        return -1
    
    def add_salesperson(self):
        print("Thêm nhân viên bán hàng mới")
        print()
        while True:
            id_inp = input("Mã nhân viên: ").strip().upper()
            index = self.find_index_by_id(id_inp)
            if not id_inp:
                print("Mã nhân viên không được rỗng")
            elif index != -1:
                print("Mã nhân viên không được trùng")
            else:
                break
            
        while True:
            name_inp = input("Họ tên nhân viên: ").strip().title()
            if not name_inp:
                print("Họ tên nhân viên không được rỗng")
            else:
                break
        
        while True:
            base_salary = input("Lương cứng: ").strip()
            try: 
                base_salary = int(base_salary)
                if base_salary < 0:
                    print("Lương cứng phải lớn hơn hoặc bằng 0")
                else:
                    break
            
            except ValueError:
                print("Vui lòng nhập số nguyên")
        
        while True:
            sales_amount = input("Doanh số bán hàng: ").strip()
            try: 
                sales_amount = int(sales_amount)
                if sales_amount < 0:
                    print("Doanh số bán hàng phải lớn hơn hoặc bằng 0")
                else:
                    break
            
            except ValueError:
                print("Vui lòng nhập số nguyên")
        
        while True:
            commission_rate = input("Tỷ lệ hoa hồng: ").strip()
            try: 
                commission_rate = float(commission_rate)
                if commission_rate < 0 or commission_rate > 100:
                    print("Tỷ lệ hoa hồng phải là số từ 0 đến 100")
                else:
                    break
            
            except ValueError:
                print("Vui lòng nhập số nguyên")
        
        new_emp = Salesperson(id_inp, name_inp, base_salary, sales_amount, commission_rate)
        self.salespersons.append(new_emp)
        print("Thêm nhân viên bán hàng thành công!")
        
    '''
Chức năng 1. Hiển thị danh sách nhân viên bán hàng (15 điểm)
Hiển thị danh sách nhân viên bán hàng dạng bảng gồm các cột:
Mã nhân viên
Họ tên nhân viên
Lương cứng
Doanh số bán hàng
Tỷ lệ hoa hồng
Tiền hoa hồng
Tổng thu nhập
Phân loại thu nhập
Nếu danh sách rỗng, hiển thị thông báo:  “Danh sách nhân viên bán hàng đang rỗng!”

    '''
    
    def show_all(self):
        if not self.salespersons:
            print("Danh sách nhân viên bán hàng đang rỗng!")
            return
        
        print("Hiển thị danh sách nhân viên bán hàng")
        print()
        table = []
        for emp in self.salespersons:
            list_emp = [emp.id, emp.name, f'{emp.base_salary:,} VND', emp.sales_amount, f'{emp.commission_rate} %', f'{emp.commission_amount} VND', f'{int(emp.total_income):,} VND', emp.income_type]
            table.append(list_emp)
            
        print(tabulate(table, headers=['Mã nhân viên', 'Họ tên', 'Lương cứng', 'Doanh số bán hàng', 'Tỷ lệ hoa hồng' ,'Tiền hoa hồng', 'Tổng thu nhập', 'Phân loại thu nhập'], tablefmt='grid'))
    
    
    '''
Chức năng 3. Cập nhật nhân viên bán hàng (20 điểm)
Người dùng nhập mã nhân viên cần cập nhật.
Nếu mã nhân viên không tồn tại, hiển thị: “Không tìm thấy nhân viên bán hàng cần cập nhật!”
Nếu tồn tại, cho phép cập nhật:
Lương cứng
Doanh số bán hàng
Tỷ lệ hoa hồng

    '''
    
    def update_salesperson(self):
        if not self.salespersons:
            print("Danh sách nhân viên bán hàng đang rỗng!")
            return
        
        print("Cập nhật nhân viên bán hàng")
        print()
        while True:
            id_inp = input("Mã nhân viên: ").strip().upper()
            index = self.find_index_by_id(id_inp)
            if not id_inp:
                print("Mã nhân viên không được rỗng")
            elif index == -1:
                print("Không tìm thấy nhân viên bán hàng cần cập nhật!")
                return
            else:
                break
    
        while True:
            base_salary = input("Lương cứng: ").strip()
            try: 
                base_salary = int(base_salary)
                if base_salary < 0:
                    print("Lương cứng phải lớn hơn hoặc bằng 0")
                else:
                    break
            
            except ValueError:
                print("Vui lòng nhập số nguyên")
        
        while True:
            sales_amount = input("Doanh số bán hàng: ").strip()
            try: 
                sales_amount = int(sales_amount)
                if sales_amount < 0:
                    print("Doanh số bán hàng phải lớn hơn hoặc bằng 0")
                else:
                    break
            
            except ValueError:
                print("Vui lòng nhập số nguyên")
        
        while True:
            commission_rate = input("Tỷ lệ hoa hồng: ").strip()
            try: 
                commission_rate = float(commission_rate)
                if commission_rate < 0 or commission_rate > 100:
                    print("Tỷ lệ hoa hồng phải là số từ 0 đến 100")
                else:
                    break
            
            except ValueError:
                print("Vui lòng nhập số nguyên")
                
        self.salespersons[index] = Salesperson(self.salespersons[index].id, self.salespersons[index].name, base_salary, sales_amount, commission_rate )
        print("Cập nhật nhân viên thành công")
        
        
    '''
Chức năng 4. Xóa nhân viên bán hàng (15 điểm)
Người dùng nhập mã nhân viên cần xóa. 
Nếu mã nhân viên không tồn tại, hiển thị: “Không tìm thấy nhân viên bán hàng cần xóa!”
Nếu tồn tại, hỏi xác nhận: Bạn có chắc muốn xóa nhân viên bán hàng này không? (Y/N): 
Nếu nhập Y hoặc y → xóa nhân viên bán hàng
Nếu nhập N hoặc n → hủy thao tác
Các lựa chọn khác → thông báo lựa chọn không hợp lệ

    '''
    
    def delete_salesperson(self):
        if not self.salespersons:
            print("Danh sách nhân viên bán hàng đang rỗng!")
            return
        
        print("Xóa nhân viên bán hàng")
        print()
        
        while True:
            id_inp = input("Mã nhân viên: ").strip().upper()
            index = self.find_index_by_id(id_inp)
            if not id_inp:
                print("Mã nhân viên không được rỗng")
            elif index == -1:
                print("Không tìm thấy nhân viên bán hàng cần xóa!")
                return
            else:
                break
    
        while True:
            confirm = input("Bạn có chắc muốn xóa nhân viên bán hàng này không? (Y/N): ").strip().lower()
            if not confirm:
                print("Lựa chọn hiện đang trống")
            elif confirm == 'y':
                self.salespersons.pop(index)
                print("Xóa nhân viên bán hàng thành công")
                return
            elif confirm == 'n':          
                print("Bạn đã hủy thao tác")
                return
            else:
                print("lựa chọn không hợp lệ")
                
    '''
Chức năng 5. Tìm kiếm nhân viên bán hàng (15 điểm)
Chương trình hỗ trợ tìm kiếm theo tên nhân viên.
Yêu cầu
Tìm kiếm gần đúng
Không phân biệt chữ hoa, chữ thường
Có thể tìm theo một phần tên nhân viên
Nếu không tìm thấy hiển thị không tìm thấy nhân viên

    '''
    
    def search_salesperson(self):
        if not self.salespersons:
            print("Danh sách nhân viên bán hàng đang rỗng!")
            return
        
        print("Tìm kiếm nhân viên bán hàng")
        print()
        key_word = input("Tìm kiếm theo tên nhân viên: ").strip().lower()
        table = []
        for emp in self.salespersons:
            if key_word in emp.name.lower():
                list_emp = [emp.id, emp.name, emp.base_salary, emp.sales_amount, emp.commission_rate, emp.commission_amount, emp.total_income, emp.income_type]
                table.append(list_emp)
                
        if not table:
            print("Không tìm thấy nhân viên hợp lệ")
            return
        
        print(tabulate(table, headers=['Mã nhân viên', 'Họ tên', 'Lương cứng', 'Doanh số bán hàng', 'Tỷ lệ hoa hồng' ,'Tiền hoa hồng', 'Tổng thu nhập', 'Phân loại thu nhập'], tablefmt='grid'))
        
        
def main():
    manager = SalespersonManager()
    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách nhân viên bán hàng
2. Thêm nhân viên bán hàng mới
3. Cập nhật nhân viên bán hàng
4. Xóa nhân viên bán hàng
5. Tìm kiếm nhân viên bán hàng
6. Thoát
=====================================
Nhập lựa chọn của bạn: """).strip()
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Vui lòng nhập số nguyên!!!")
            continue
    
        match choice:
            case 1:
                manager.show_all()
                
            case 2:
                manager.add_salesperson()
                
            case 3:
                manager.update_salesperson()
                
            case 4:
                manager.delete_salesperson()
                
            case 5:
                manager.search_salesperson()
                
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý nhân viên bán hàng!")
                break
                
            case _:
                print("Vui lòng nhập từ 1-6!!!!")
                
                
                
if __name__ == "__main__":
    main()                