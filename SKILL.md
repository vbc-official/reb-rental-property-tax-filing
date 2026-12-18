---
name: reb-rental-property-tax-filing
description: >-
  Kích hoạt khi: Khi cá nhân hoặc hộ gia đình phát sinh hợp đồng cho thuê nhà, căn hộ, mặt bằng hoặc kho xưởng. Hướng dẫn tính toán chính xác nghĩa vụ thuế GTGT, thuế TNCN, lệ phí môn bài và quy trình kê khai, nộp thuế đối với cá nhân và hộ gia đình cho thuê nhà ở, văn phòng, mặt bằng kinh doanh theo quy định thuế hiện hành. Đầu ra: Bảng tính chi tiết thuế GTGT, TNCN và Lệ phí môn bài theo từng kỳ thanh toán.
---

# Tính và kê khai thuế cho thuê nhà, văn phòng, mặt bằng (GTGT + TNCN)

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Repository:** `vbc-official/reb-rental-property-tax-filing`

## 1. Khi nào kích hoạt
- Khi cá nhân hoặc hộ gia đình phát sinh hợp đồng cho thuê nhà, căn hộ, mặt bằng hoặc kho xưởng.
- Khi doanh nghiệp thuê nhà của cá nhân và cần xác định nghĩa vụ khấu trừ, kê khai nộp thay thuế để tính vào chi phí được trừ.
- Khi cần tối ưu phương án hợp đồng (giá đã gồm thuế hay chưa gồm thuế) và lịch kê khai theo kỳ thanh toán hoặc theo năm.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Thông tư 40/2021/TT-BTC và Thông tư 100/2021/TT-BTC hướng dẫn thuế GTGT, thuế TNCN và quản lý thuế đối với hộ kinh doanh, cá nhân kinh doanh.
- Nghị định 139/2016/NĐ-CP và Nghị định 22/2020/NĐ-CP về Lệ phí môn bài.
- Luật Quản lý thuế số 38/2019/QH14 và Thông tư 80/2021/TT-BTC về mẫu biểu tờ khai 01/TTS.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hợp đồng thuê và doanh thu năm dương lịch** | Giá thuê hàng tháng, kỳ hạn thanh toán, tiền đặt cọc (nếu có bù trừ tiền thuê), thời gian bắt đầu và kết thúc thuê trong năm. |
| **Thỏa thuận bên chịu thuế** | Xác định giá thuê đã bao gồm thuế (Gross) hay chưa bao gồm thuế (Net), và bên nào trực tiếp kê khai nộp thuế. |
| **Tổng doanh thu cho thuê tại tất cả địa điểm** | Tổng tiền thuê từ các hợp đồng cho thuê tài sản khác nhau của cùng một cá nhân trong năm dương lịch. |
| **Hồ sơ pháp lý bên cho thuê và bên thuê** | Mã số thuế cá nhân, CCCD của chủ nhà; mã số thuế doanh nghiệp (nếu bên thuê là tổ chức khai thay). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định ngưỡng doanh thu chịu thuế trong năm dương lịch
  - Cộng tổng doanh thu cho thuê phát sinh trong năm dương lịch (từ 01/01 đến 31/12) của cá nhân tại tất cả các hợp đồng thuê tài sản.
  - Kiểm tra ngưỡng miễn thuế 100 triệu đồng/năm theo Thông tư 100/2021/TT-BTC (lưu ý tính theo doanh thu trọn 12 tháng hay theo từng tháng thực tế phát sinh theo hướng dẫn hiện hành).

### Bước 2: Quy đổi doanh thu tính thuế (nếu giá thuê chưa bao gồm thuế)
  - Nếu hợp đồng ghi giá Net (bên thuê trả thay thuế cho chủ nhà), thực hiện quy đổi doanh thu chưa thuế sang doanh thu đã có thuế để làm căn cứ tính đúng thuế GTGT và TNCN.
  - Tách riêng các khoản thu hộ, chi hộ điện nước đúng hóa đơn thực tế (nếu có) khỏi doanh thu tính thuế cho thuê.

### Bước 3: Tính số thuế GTGT, thuế TNCN và Lệ phí môn bài phải nộp
  - Áp dụng tỷ lệ thuế suất cho hoạt động cho thuê tài sản: 5% thuế GTGT và 5% thuế TNCN trên doanh thu tính thuế.
  - Xác định mức Lệ phí môn bài theo bậc doanh thu năm (trên 100 đến 300 triệu: 300.000đ; trên 300 đến 500 triệu: 500.000đ; trên 500 triệu: 1.000.000đ).

### Bước 4: Lập tờ khai 01/TTS và nộp hồ sơ qua cổng Thuế điện tử
  - Chọn hình thức kê khai theo từng lần phát sinh kỳ thanh toán hoặc khai một lần theo năm dương lịch.
  - Đính kèm Phụ lục 01-1/BK-TTS, bản sao hợp đồng thuê (nộp lần đầu hoặc khi có phụ lục điều chỉnh) và nộp qua thuedientu.gdt.gov.vn hoặc Chi cục Thuế nơi có tài sản.

### Bước 5: Lưu trữ chứng từ nộp thuế để hạch toán chi phí doanh nghiệp
  - Đối với bên thuê là doanh nghiệp: lưu giữ Hợp đồng thuê, chứng từ thanh toán tiền thuê và giấy nộp tiền thuế vào NSNN (hoặc biên lai thuế) để hạch toán chi phí được trừ TNDN.
  - Theo dõi hạn nộp tờ khai và tiền thuế chậm nhất là ngày thứ 10 kể từ ngày bắt đầu thời hạn cho thuê của kỳ thanh toán (nếu khai theo kỳ) hoặc ngày cuối cùng của tháng đầu tiên năm tiếp theo (nếu khai theo năm).

## 5. Công thức & Quy tắc kiểm soát
- Thuế GTGT phải nộp = Doanh thu tính thuế GTGT x 5%; Thuế TNCN phải nộp = Doanh thu tính thuế TNCN x 5%.
- Công thức quy đổi giá Net sang giá Gross (tính thuế trên doanh thu đã có thuế): Doanh thu tính thuế = Giá thuê Net / (1 - 0,10) = Giá thuê Net / 0,9.
- Cá nhân cho thuê tài sản có tổng doanh thu trong năm dương lịch từ 100 triệu đồng trở xuống không phải nộp thuế GTGT, thuế TNCN và Lệ phí môn bài.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Tính sai thuế theo công thức lấy trực tiếp 10% nhân với giá Net thay vì quy đổi sang giá Gross (chia cho 0,9), dẫn đến bị truy thu phần thiếu và tiền chậm nộp.
- [!] Cá nhân có nhiều nhà cho thuê ở các quận/tỉnh khác nhau, mỗi nơi dưới 100 triệu/năm nhưng tổng cộng trên 100 triệu/năm vẫn thuộc diện phải nộp thuế.
- [!] Doanh nghiệp thuê nhà trả tiền mặt trên 20 triệu đồng hoặc thiếu chứng từ nộp thuế thay khi hợp đồng thỏa thuận bên thuê chịu thuế, dẫn đến bị loại chi phí được trừ khi quyết toán thuế TNDN.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính chi tiết thuế GTGT, TNCN và Lệ phí môn bài theo từng kỳ thanh toán.
- [ ] Bộ hồ sơ kê khai thuế mẫu 01/TTS và Phụ lục 01-1/BK-TTS.
- [ ] Lịch nhắc hạn kê khai và nộp thuế theo kỳ thanh toán hoặc theo năm.
- [ ] Checklist chứng từ hợp lệ cho doanh nghiệp đi thuê để hạch toán chi phí được trừ.
