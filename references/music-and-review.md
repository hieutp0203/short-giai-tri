# Chọn nhạc và kiểm tra nghe–nhìn

## Phiếu sound

Áp dụng R01–R04 và R09–R10 trong [edit-rules.md](edit-rules.md). Với dự án này, khảo sát remix Việt trước khi chuyển sang bài chậm vì ý lời hợp. Giữ khả năng chọn nhạc dịu và instrumental có chủ đích; xác minh đúng đoạn có lời trước khi giới thiệu là vocal. Sau khi người dùng chọn sound/đoạn, dựng theo nó và giữ lựa chọn đó qua các sửa crop hoặc thay cảnh.

Lưu một hàng cho mỗi phiên bản định dùng.

| Trường | Nội dung |
|---|---|
| Clip | URL, tài khoản, ngày đăng, ngày kiểm tra |
| Tín hiệu lan truyền | Số liệu đã quan sát, thời gian tăng nếu có, các clip mới dùng cùng sound |
| Thị trường | Khu vực và kiểu nội dung đã tìm |
| Sound | Tên bài, người phối, phiên bản, URL hoặc ID có thật |
| Đoạn dùng | In/out trong file tham chiếu và trong bài nếu đã xác minh |
| Cấu trúc | Câu hát, lấy đà, điểm rơi, hook nhạc cụ, cách kết |
| Giả thuyết hình | Cảnh mở, hành động chính, phản ứng, kết |
| Kiểm chứng | Đã xem clip nào, nghe phần nào, dữ liệu nào còn thiếu |

Tìm video, sound và hashtag theo khu vực trong TikTok Creative Center hoặc qua giao diện và nguồn dữ liệu truy cập được. Dùng trang sound và video gần đây để hiểu cách nhạc được khai thác. Với Douyin, thử 混剪, 游戏剪辑, 古风, 卡点 cùng nhóm nội dung cụ thể, rồi truy về sound. Kiểm tra ngày và tín hiệu sử dụng mới tại lần tìm.

Trước khi nghe, dùng tên bài cùng Remix, DJ版, Dance Remix, người phối hoặc 剪辑版 để thu hẹp ứng viên. Với đoạn đã được duyệt, tìm thêm video dùng cùng sound và các sound lân cận. Giữ độ mở khi footage, thị trường hoặc cảm xúc thay đổi.

## Câu nhạc và marker

Phân loại mốc thành bắt đầu câu, kết câu, lấy đà, nhấn, động tác, thoại và khoảng thở. Onset thể hiện biến đổi tín hiệu âm thanh. Đánh giá thêm vai trò của biến đổi đó trong câu nhạc và hành động.

Transcript hỗ trợ hiểu lời. Waveform hỗ trợ đo thời gian và mức âm thanh. Đánh giá giai điệu, groove, tính cuốn và chuyển cảnh bằng khả năng nghe–nhìn có sẵn. Ghi công cụ và phạm vi thực sự đã kiểm tra khi giới hạn cảm nhận ảnh hưởng tới kết luận.

Đoạn nhạc có thể hoạt động nhờ vocal, giai điệu, nhịp, khoảng ngắt, thoại, âm thanh gốc hoặc đổi sắc thái. Chọn mật độ cắt sau khi xác định điều dẫn sự chú ý.

## Rà phần kết

- So thời điểm kết hình với thời điểm nhạc thực sự dừng, kể cả fade và vùng im được pad.
- Xác nhận chủ đích của khoảng im hoặc coda bằng brief và bản nghe–nhìn.
- Khi bỏ cảnh, cập nhật marker, thời lượng audio, fade, nhịp chuyển và cảnh cuối.
- Khi nối nhạc, kiểm tra câu nhạc và điểm nối. Giữ pitch/tempo theo lựa chọn dựng.
- Khi có thoại, kiểm tra cả lúc hạ nhạc và lúc hồi nhạc sau lời nói.

## Rà hình và chuyển động

Áp dụng R05–R08 trong [edit-rules.md](edit-rules.md). So cả nội dung cảnh giữa các phiên bản, không chỉ khoảng nguồn trùng trong một timeline. Xem cả đường đi của máy quay; nếu nguồn lia xuống nền hoặc cắt sang tán cây thì đổi select thay vì chỉ giảm zoom.

Dùng contact sheet để tìm cảnh và lỗi bố cục. Xem dày hơn ở đoạn quan trọng để kiểm tra hướng chuyển động, biên mask, độ nhòe, tốc độ chuyển và sự liên tục của hành động.

Với nguồn ngang thành dọc, xác định vùng chủ thể cho từng shot. Chọn crop, tracking, split layout hoặc hình rộng trên nền phù hợp theo mục đích. Xử lý letterbox, phụ đề và UI theo tọa độ thật. Giữ HUD hoặc phụ đề khi cần để truyền tải nội dung.

Ghi nhận có thể đối chiếu, chẳng hạn “đã xem đoạn 08–11 giây để kiểm tra pha phản đòn” và “người dùng duyệt demo v2”. Đánh dấu mức chắc chắn của các kết luận cảm nhận.
