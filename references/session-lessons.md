# Phiên dựng Nghịch Thủy Hàn

## Phản hồi đã chốt sau các lượt sửa

Người dùng phản hồi “tốt rồi” với các bản 04/08 sau sửa mắt đầu và lặp cảnh, rồi giao thử footage 21-44-51 có nam–nữ. Các ghi chú “chờ duyệt” phía trên là trạng thái lịch sử của lúc ghi.

| Lỗi thực tế | Rule áp dụng |
|---|---|
| Dùng lại Ciray của 04 cho dự án mới quá sớm | R01–R02. Đọc footage, thử sound mới và xét lại mạch hình; bài đã duyệt không tự thành lựa chọn cho mọi dự án |
| Bản Việt đầu của lượt thử mới bị chê; C Khiên Ti Hí DJ được chọn | Ưu tiên khảo sát remix có nhịp và diễn biến phù hợp. Không suy thành cấm nhạc Việt, luôn chọn C hoặc luôn cần nhạc giật |
| Đoạn số 02 Sự Thật Đã Bỏ Quên được người dùng xác nhận không có lời | R03. Lỗi nằm ở đoạn được gửi; không kết luận cả bài không lời. Kết quả ASR lặp quảng cáo không được dùng để xác nhận nội dung |
| Nhạc theo lời nhưng hình chưa theo nhịp | R04. Đánh giá câu nhạc, cụm nhấn, khoảng thở và diễn biến hành động; thay nhạc cần xét lại select và timeline |
| Inso v1 quanh giây 03–04 cận tay, crop chặt và lia sang cây | R05. Vùng nguồn 25,3 giây có vấn đề về nội dung máy quay; giảm zoom không đủ |
| Góc thay đầu tiên lại lia xuống nền | R05/R10. Contact sheet thưa bỏ sót diễn biến giữa shot. Bản cuối chuyển sang vùng nguồn 40 giây với bố cục rộng 64% cho riêng shot đó |
| Cuối Inso lại dùng footage cửa/phi tiêu quen từ các bản trước | R07–R08. So lặp theo nội dung giữa các bản, không chỉ kiểm tra chồng source in/out. Thay toàn bộ phần này bằng footage tuyết 22-04-51, từ toàn cảnh sau trận đến cận biểu cảm |

Người dùng đã chọn đúng trích đoạn 03 mashup Sơn Thủy Trùng Mây × Thủy Chung, cover Inso. Bản Inso v2 giữ đoạn 14,4–42,2 giây, timeline 27,8 giây; đổi sang phần Thủy Chung quanh giây 13,5. Sau sửa crop và phần kết, người dùng phản hồi “ok tốt rồi” rồi yêu cầu lưu lỗi thành rule.

Bản được duyệt trong ca này

```text
E:\Youtube's Brain\outputs\short-giai-tri\Song-hanh\Inso-Remix\Song-hanh-Inso-Demo-v2.mp4
```

Demo 720 × 1280, 30 fps, 6.884.537 bytes. Giải mã, giới hạn dung lượng và tín hiệu nhạc cuối đã kiểm tra. Phản hồi người dùng là bằng chứng chấp nhận sản phẩm; không mô tả các kiểm tra kỹ thuật đó thành việc assistant đã tự nghe và xem liên tục toàn bộ bản xuất. Các mốc thời gian, mức scale và lựa chọn kết tuyết chỉ thuộc trường hợp này.


Ngày thực hành 2026-12-02. Người dùng giao footage tại `C:\Users\Admin\Videos\Test`, yêu cầu assistant học và dựng bằng FilmCraft, rồi phản hồi qua nhiều bản xuất.

Người dùng ban đầu đặt giới hạn dưới 30 giây, sau đó bỏ giới hạn để ưu tiên sản phẩm hoàn chỉnh. Hai bài giữ để phát triển là Ciray Remix và 咏春DJ. Mục tiêu chọn nhạc là xu hướng có thể kiểm chứng qua video thực tế.

| Hiện tượng | Cách sửa và bài học |
|---|---|
| Nhạc tự ghép bằng dây gảy/trống bị chê | Tìm bản phối và câu nhạc có bằng chứng sử dụng, thử trên hình |
| Nhiều remix vẫn chưa đạt | Giữ đúng bản và đoạn được duyệt, đánh giá tiếp từng ứng viên theo ngữ cảnh |
| Quanh giây 09 crop sát và đổi góc gây rối | Mở rộng hình, giữ động tác liên tục, chuyển hiệu ứng sang điểm dẫn cảnh |
| Khoảng giây 05 có shot hồ sen lỗi | Bỏ shot, cập nhật thời lượng và ghi vùng nguồn lỗi trong select |
| Hình kéo dài sau khi hết nhạc | So tín hiệu thật với kết hình, rút cảnh phụ, chỉnh fade và coda |
| Người dùng đề nghị tăng nhịp ở đoạn kèn | Thử chuỗi khoảng 8 giây với shot 0,6–1,2 giây, giữ đoạn đánh chính và cảnh kết rõ |
| Bản 08 lặp cảnh ngoài chủ đích | Audit source in/out toàn timeline, thay các khoảng dùng lại bằng select chưa dùng. Xem cả các góc gần giống dù không trùng frame. Chỉ giữ motif có lý do |
| Đề xuất đảo mở mắt đầu thành nhắm mắt | Thử nhắm mắt để vào hồi tưởng và mở mắt cuối để trở về. Kiểm tra chuyển động đảo, không đảo cả âm thanh hay cả video. Đây là phương án đang kiểm tra, chưa được người dùng duyệt |
| Cần test qua Discord | Xuất demo 720p, đo dung lượng và gửi path tuyệt đối |

## Bản cuối để đối chiếu trên máy này

```text
E:\Youtube's Brain\outputs\short-giai-tri\Discord-demo-v2\04-Ciray-Demo-v2.mp4
E:\Youtube's Brain\outputs\short-giai-tri\Discord-demo-v2\08-Vong-Xuan-DJ-Demo-v2.mp4
```

Bản 4 dài 30,2 giây và 7.994.921 bytes. Bản 8 dài 40,2 giây và 8.645.327 bytes. Cả hai là 720 × 1280, 30 fps, AAC stereo, MP4 faststart. Project `.fcproj` cùng tên giữ sequence 1080 × 1920. Hai demo được người dùng phản hồi “tốt” trước phần rút kinh nghiệm.

Lần sửa cuối bỏ shot hồ sen ở cả hai bản. Bản 4 rút cảnh kỵ binh phụ. Bản 8 thay một phần kỵ binh bằng chuỗi theo đoạn kèn. Kết hình được căn lại với đuôi nhạc.

Các script lịch sử ở `.cache/` có thể mất. Khi tái sử dụng, ưu tiên project còn mở được và schema CLI hiện tại. Giữ tên nhạc, thời lượng, bitrate và nhịp cắt ở đây cùng bối cảnh của trường hợp này.

## Brain liên quan

Rule rút từ các lần sửa nằm trong [edit-rules.md](edit-rules.md). Dùng rule theo điều kiện và phạm vi kiểm chứng của từng bản.

Trong Youtube's Brain, tra `wiki/short-giai-tri/short-giai-tri.md` và các bài chọn nhạc, bóc tách clip, marker, keyframe, mask, J/L-cut, đối chiếu CapCut–FilmCraft. Tìm theo tên khi workspace đổi vị trí.

Video Crom Creator tại `https://youtu.be/hXyhwFDPG5Q` bổ sung vòng giao việc, xem kết quả, phản hồi, sửa và đóng gói chỉ dẫn. Lần đối chiếu dùng transcript đã lưu cùng 35 khung hình chọn theo mốc. Ghi riêng phạm vi kiểm tra ảnh, lời nói và khả năng đánh giá nhạc/chuyển động.

## Bản sửa sau phản hồi lặp cảnh

Bản 08 Demo-v3 giữ 40,2 giây, thay các select trùng trong đoạn kèn, sửa thêm các khoảng nguồn chồng ở phần mở đầu, cảnh tay và coda. Chỉ giữ hai lần dùng cảnh mắt, lần đầu đảo ngược và lần cuối chạy xuôi. So khoảng nguồn là kiểm tra kỹ thuật, vẫn cần xem chuyển động để đánh giá sự đa dạng và mạch cảm xúc. Bản này đang chờ người dùng đánh giá.

Người dùng yêu cầu áp dụng cảnh nhắm mắt đầu cho cả bản 04. Bản 04 Demo-v3 đảo clip mắt đầu, giữ mắt cuối xuôi, thời lượng 30,2 giây và nhạc như bản v2. Bản 08 Demo-v3 đã qua kiểm tra giải mã, giới hạn 9 MB và tín hiệu nhạc cuối. Chuỗi ảnh đầu/giữa/cuối thể hiện mắt đầu nhắm lại và mắt cuối mở ra. Chưa coi phản hồi duyệt bản v2 là duyệt thay đổi v3.
