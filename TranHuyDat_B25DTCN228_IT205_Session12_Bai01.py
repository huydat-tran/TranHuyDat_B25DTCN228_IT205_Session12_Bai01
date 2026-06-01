# INPUT:
# - Menu (1-5)
# - Mã sản phẩm (string)
# - Tên sản phẩm (string)
# - Số lượng (int)
# - Đơn giá (int)

# OUTPUT:
# - Danh sách sản phẩm trong giỏ hàng
# - Tổng số lượng và tổng tiền
# - Thông báo thêm, sửa, xóa, lỗi

# GIẢI PHÁP:
# - Sử dụng List chứa Dictionary để lưu sản phẩm.
# - Duyệt danh sách bằng for để tìm sản phẩm theo mã.
# - Nếu mã tồn tại thì cập nhật dữ liệu.
# - Nếu mã chưa tồn tại thì thêm mới.
# - Kiểm tra dữ liệu hợp lệ trước khi xử lý.
# Pseudocode
# Khởi tạo cart_items
# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu 1:
#         Hiển thị giỏ hàng
#         Tính tổng số lượng và tổng tiền
#     Nếu 2:
#         Nhập thông tin sản phẩm
#         Kiểm tra dữ liệu
#         Nếu mã tồn tại:
#             Cộng dồn số lượng
#         Ngược lại:
#             Thêm sản phẩm mới
#     Nếu 3:
#         Nhập mã sản phẩm và số lượng mới
#         Tìm sản phẩm
#         Nếu tìm thấy:
#             Cập nhật số lượng
#         Ngược lại:
#             Báo không tồn tại
#     Nếu 4:
#         Nhập mã sản phẩm
#         Tìm và xóa sản phẩm
#         Nếu không tìm thấy:
#             Báo không tồn tại
#     Nếu 5:
#         Thoát chương trình
#     Ngược lại:
#         Báo lựa chọn không hợp lệ

cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
	print('\n========== SHOPEE CART MANAGEMENT SYSTEM ==========')
	print('1. Xem chi tiết giỏ hàng và tính tổng tiền')
	print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
	print("3. Cập nhập số lượng của sản phẩm")
	print('4. Xóa sản phẩm khỏi giỏ hàng')
	print('5. Thoát chương trình')
	print('====================================================')
	choice = input('Mời bạn lựa chọn: ')

	match choice:
		case '1':
			if not cart_items:
				print('Giỏ hàng đang trống')
			else:
				total_money = 0
				total_quantity = 0

				print('- CHI TIẾT SẢN PHẨM -')
				print("-"*96)
				print(f"{'STT':<4} | {'Mã SP':<10} | {'Tên SP':<30} | {'SL':<3} | {'Đơn giá':<21} | {'Thành tiền':<20}")
				print("-"*96)

				for index, item in enumerate(cart_items,start=1):
					total_quantity += item['number']
					sub_total = item['price'] * item['number']
					total_money += sub_total

					print(f"{index:<4} | {item['id']:<10} | {item['name']:<30} | {item['number']:<3} | {item['price']:>20,}đ | {sub_total:>12,}đ")
				print("-"*96)
				print("=> Tổng số sản phẩm:",total_quantity)
				print(f"=> Tổng số tiền: {total_money:,}đ")
		
		case '2':
			input_id = input("Nhập mã sản phẩm: ").strip().upper()
			if not input_id:
				print('Mã sản phẩm không được để trống')
				continue

			amount = int(input('Nhập vào số lượng sản phẩm muốn thêm: '))
			if amount <= 0:
				print('Lỗi giá sản phẩm hoặc số lượng phải lớn hơn 0')
				continue

			for item in cart_items:
				if item['id'] == input_id:
						item['number'] += amount
						print("Đã thêm số lượng thành công")
						break
						
			else:
				product_name = input("Nhập tên sản phẩm: ").strip()
				
				try:
					price = int(input("Nhập vào giá tiền: "))
					if price < 0:
						print('Lỗi giá sản phẩm lớn hơn 0')
						continue
				except ValueError:
					print("Giá sản phẩm không hợp lệ")
					continue

				cart_items.append({
					'id': input_id,
					'name': product_name,
					'number': amount,
					'price': price
				})
				print("Đã thêm sản phẩm thành công")

		case '3':
			input_id = input("Nhập vào id sản phẩm: ").strip().upper()
			
			if not input_id:
				print("ID sản phẩm không được để trống")
				continue

			for item in cart_items:
				if item['id'] == input_id:
					try:
						amount = int(input("Nhập Số lượng sản phẩm mới: "))

						if amount <= 0:
							print("Số lượng sản phẩm phải lớn hơn 0")
							break
					except ValueError:
						print("Số lượng sản phẩm không hợp lệ")
						break
					
					item['number'] = amount
					print("Đã cập nhập số lượng sản phẩm thành công")
					break
			else:
				print('Không tìm thấy sản phẩm')
		
		case '4':
			input_id = input("Nhập id sản phẩm muốn xóa: ").strip().upper()

			if not input_id:
				print("Mã sản phẩm không được để trống")
				continue
			
			for item in cart_items:
				if item['id'] == input_id:
					cart_items.remove(item)
					print("Đã xóa sản phẩm thành công")
					break
			else:
				print("Không tìm thấy mã sản phẩm")

		case '5':
			print('Đang thoát chương trình')
			break
		
		case _:
			print("Lựa chọn sai yêu cầu")