# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                           | Kết quả in ra khi hợp lệ                                                                                                               | Thông báo trong các bẫy                                                                                                                                                                                |
| ----------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1           | sdt(str),<br />thuốc(str),<br />số lượng(int) | Tạo đơn thành công                                                                                                                    | Lỗi sdt: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br />+) Lỗi thuốc: `Dòng thuốc sai dạng: <phần sai>`<br />+) Nếu lặp thuốc: `Thuốc lặp trong đơn: <MÃ>`,   |
| 2           | sdt(str)                                          | +) Nếu chọn danh sách đơn: In Các đơn: DT0001, DT0003<br />+) Nếu chọn thuốc mua nhiều nhất : In Mua nhiều nhất: VITC (4) | Lỗi sdt: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`                                                                                                                                |
| 3           | sdt(str)                                          | In : đã hủy đơn của sdt đó                                                                                                         | `Lỗi sdt: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br />Hủy hết đơn của khách: Tra cứu khách đó báo chưa có đơn; hủy lại đơn đã hủy báo không có đơn. |
| 4           | Không có                                        | In : Tạm biệt và hẹn gặp lại                                                                                                         | Lỗi số chức năng: Chỉ nhập số từ 1 đến 4                                                                                                                                                         |

## 2. Luồng chương trình

1. Luồng chính (while True)
   Khởi tạo sổ mẫu make_book().

In menu 1–4 → 1: Tạo đơn | 2: Tra cứu | 3: Hủy đơn | 4: Thoát | khác: báo lỗi.

2. Từng chức năng
   Tạo đơn: Trim SĐT (10 số, đầu 0) → tách ,, check dạng MÃ xSL (2–8 ký tự, 1–10), dùng set chặn trùng → hợp lệ mới sinh DTxxxx, ghi 2 dict.

	Tra cứu: Check SĐT có đơn → 1: in ma_don_theo_khach[sdt] → 2: cộng dồn qua don_theo_ma, lấy max bằng > (giữ cái đầu nếu hòa).

	Hủy đơn: Chuẩn hóa mã → xóa ở don_theo_ma và ma_don_theo_khach[sdt] → list rỗng thì xóa key SĐT.

	Thoát: break.

## 3. Hai dict sau từng thao tác

| Thao tác                                                | orders                             | by_phone                                        |
| -------------------------------------------------------- | ---------------------------------- | ----------------------------------------------- |
| 0. Khởi tạo (make_book())                             | `DT0001`, `DT0002`, `DT0003` | 0912345678: [DT0001, DT0003]; <sdt_2>: [DT0002] |
| 1. Tra cứu `0912345678` → `1`                     | Không đổi                       | Không đổi                                    |
| 2.Tra cứu `0912345678` → `2`                       | Không đổi                       | Không đổi                                    |
| 3. Tạo đơn lỗi lặp (`PARA x1, VITC x2, para x3`) | **Không đổi**             | Không đổi                                    |
| 4. Tạo đơn lỗi dạng (`AMOX 2`                    | Không đổi                       | Không đổi                                    |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

**1. Tránh nhảy mã / lỗ hổng mã đơn:** Nếu sinh `DTxxxx` và tăng biến đếm trước khi validate, các đơn lỗi sẽ làm mã đơn bị hổng số (vi phạm bẫy mã đơn liên tục).

**2. Tránh ghi dữ liệu rác (atomic / rollback-free):** Nếu lỡ ghi vào `orders` rồi mới phát hiện lỗi, phải xóa lại hoặc dễ lệch giữa `orders` và `by_phone`.

**Big-O** 

	1. Tra theo khách (`dict` → `list`): **$O(1)$** lấy danh sách đơn,

	2. Duyệt `list` toàn bộ đơn: **$O(n)$** mỗi lần tra.
