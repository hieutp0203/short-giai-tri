# Cụm hiệu ứng giới thiệu chân dung

Đọc khi dựng màn xuất hiện nhân vật, ảnh lặp theo ô hoặc chuyển từ ảnh sang cutscene. Dùng như một lựa chọn theo brief; không áp thành công thức cho mọi montage.

## Chọn tác dụng trước khi chọn preset

- Xác định hình cần hé lộ, thời điểm người xem nhận rõ mặt và khoảng giữ hình sạch sau đó.
- Dồn hiệu ứng mạnh vào điểm thay đổi có vai trò: đổi người, đổi trạng thái hoặc màn xuất hiện. Cho ảnh trở về rõ trước khi thêm nhấn mới. Ít cảnh vẫn có thể cuốn nếu bố cục và chuyển động phục vụ nhân vật.
- Phân biệt hiệu ứng trong shot với chuyển cảnh. Scale/brightness pulse có thể tạo nhấn mà không phải thay footage ở mọi beat.

## Tách cơ chế để dựng

| Dấu hiệu cần tái tạo | Cách làm có thể dùng | Điểm phải kiểm |
|---|---|---|
| Một ảnh lặp thành ba dải ngang | Duplicate layer, crop/mask chữ nhật hoặc tile/repeat | Mặt nằm đúng trong từng dải; không cần tách nền người nếu chỉ chia ô |
| Ảnh thu thành nhiều ô rồi lao vào chân dung | Animate scale của lưới, chuyển sang layer chân dung, thêm blur trong pha phóng | Không lộ mép/ô trống; giữ điểm neo gần chủ thể; không nhòe kéo dài sau reveal |
| Viền màu thoáng qua lúc đổi hình | RGB split/chromatic aberration, tăng rồi giảm biên độ | Trả viền màu về sạch sau nhấn; không làm mắt/mặt khó đọc |
| Chân dung rõ trở lại sau một cú nhấn | Scale overshoot rồi settle; blur/brightness về nền | Phóng vừa đủ, không crop mất tai/tóc/tay; kiểm chuyển động liên tục khi có khả năng |
| Khung chụp ảnh | Overlay giao diện máy ảnh, opacity/position theo thời gian | Chỉ dùng khi hợp nội dung; đây là đồ họa giao diện, không chứng minh tác giả dùng camera 3D |

Đặt marker theo câu nhạc thực tế trước khi chốt các pha tăng → đỉnh → hồi. Không suy beat hoặc tên hook từ contact sheet, và không dùng một bộ giá trị keyframe cố định cho mọi bài. Blur, lệch màu và sáng tối là các lớp có thể bỏ bớt; không cần bật hết cùng lúc.

## Ghi mức chắc chắn khi học mẫu

- Ghi dấu hiệu nhìn thấy trước: số dải, số ô, hướng phóng, khoảng hình trở lại rõ. Tên cơ chế là cách tái tạo khả dĩ, không phải xác nhận preset/phần mềm tác giả.
- Không gọi lưới lặp là kaleidoscope nếu chưa thấy phản chiếu/đối xứng đặc trưng. Không gọi mask chữ nhật là tách người/rotoscope.
- Không suy speed ramp từ nhòe, pose đổi hoặc animation game. Muốn xác nhận đổi tốc độ cần kiểm chuyển động và cadence qua đoạn đó.
- Khi thiếu footage gốc, đánh dấu ánh sáng mềm, hạt sáng, tóc/tai và camera trong game là phần chưa tách được nguồn/hậu kỳ. Không tính toàn bộ thành kỹ năng editor thêm.
- Giữ riêng quan sát ảnh mẫu và báo cáo công cụ nghe nhìn. Nêu công cụ/đoạn/phương thức; không biến báo cáo công cụ thành tuyên bố bản thân đã nghe hoặc xem chuyển động liên tục.

## Ca tham chiếu đã phân tích

TikTok @ynn25_12, video `7714364965091626246`, 30,9 giây:
https://www.tiktok.com/@ynn25_12/video/7714364965091626246

Đối chiếu 155 ảnh mẫu 5 fps phủ clip và báo cáo vidIQ ngày 2026-12-04. Mốc xấp xỉ: 12,2–13,6s overlay máy ảnh/zoom nghiêng; 13–15,8s ba dải mặt lặp; 16–16,6s lưới nhiều ô/blur/viền màu; 16,8–17,4s chân dung game trở lại nét; sau đó giữ gần cùng bố cục. Chưa xác nhận preset, beat theo frame, speed ramp hoặc trend. Chưa thực hành tái tạo ca này, chưa có bản render được duyệt.

Ứng viên áp dụng trong kho hiện tại: S7-33 bay xuống → S7-34 cận mặt. Dựng thử ngắn khi người dùng giao thực hành; chọn khoảng nguồn và khung dọc giữ mặt rõ, so bản có/không hiệu ứng rồi mới quyết định. Không tự render chỉ vì đang ingest.
