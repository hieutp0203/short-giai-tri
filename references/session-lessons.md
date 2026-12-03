# Bài học thực hành và điều kiện kiểm lại

## Bối cảnh và trạng thái

Phiên thực hành 2026-12-02–03 dùng footage Nghịch Thủy Hàn, qua nhiều vòng chọn nhạc và feedback. Giới hạn dưới 30 giây ban đầu đã được bỏ để ưu tiên sản phẩm hoàn chỉnh. Các thông số và bài nhạc dưới đây thuộc trường hợp này, không phải công thức cho mọi short.

Trong workspace Youtube's Brain, bốn bản được giữ sau phản hồi duyệt nằm ở `short-giai-tri/exports/`:

- `04-Ciray-Demo-v3.mp4`
- `08-Vong-Xuan-DJ-Demo-v3.mp4`
- `C-CN-Khien-Ti-Hi-DJ.mp4`
- `Song-hanh-Inso-Demo-v2.mp4`

Người dùng phản hồi tốt với 04/08 sau sửa mắt đầu và lặp cảnh rồi giao thử footage có nam–nữ. Vì vậy “v3 đang chờ duyệt” trong ghi chú cũ là trạng thái đã qua. Không chuyển lời duyệt đó sang thay đổi tiếp theo. Kiểm file thực tại trước khi gửi path/tái dùng; không phục hồi đường dẫn demo-v2 đã dọn.

Kho `assets/cuts/` dùng chung có 57 select trung tính ở thời điểm tổ chức lại; tra kho trước khi cắt mới, không coi số lượng bất biến. Giữ tên nội dung, source in/out và vùng lỗi; lưu crop/effect theo project. Người dùng không cần HTML catalog. Chỉ dọn theo phạm vi cho phép và giữ nguồn gốc.

## Ca Inso đã duyệt

Người dùng chọn đúng trích đoạn 03 mashup Sơn Thủy Trùng Mây × Thủy Chung, cover Inso. Bản v2 dùng đoạn 14,4–42,2 giây, timeline 27,8 giây, chuyển phần Thủy Chung quanh giây 13,5. Đây là lựa chọn cụ thể, không suy mọi nhạc Việt hoặc đoạn instrumental đều không hợp.

Inso v1 quanh giây 03–04 cận tay/crop chặt và lia sang cây; vùng nguồn 25,3 giây vốn có vấn đề máy quay nên giảm zoom không sửa đủ. Góc thay đầu tiên lại lia xuống nền và contact sheet thưa bỏ sót. Bản cuối chuyển sang vùng nguồn 40 giây với bố cục rộng 64% riêng shot đó.

Phần kết ban đầu lại dùng footage cửa/phi tiêu quen từ các bản trước. Bản cuối thay bằng footage tuyết 22-04-51, từ toàn cảnh sau trận tới cận biểu cảm. Ca này cho thấy phải so lặp theo nội dung giữa các bản, không chỉ chồng source range trong một timeline.

Sau sửa crop và kết, người dùng phản hồi “ok tốt rồi” rồi yêu cầu lưu lỗi. Demo Inso v2 là 720 × 1280, 30 fps, 6.884.537 bytes tại lần kiểm. Kiểm giải mã/dung lượng/tín hiệu cuối và lời duyệt được ghi riêng; không mô tả chúng thành assistant đã tự nghe–nhìn liên tục. Mốc, scale và kết tuyết không phải quy tắc áp cho dự án sau.

## Chuyển lỗi thành phép kiểm

| Feedback thực tế | Cách sửa và phép kiểm phải giữ |
|---|---|
| Nhạc tự ghép và nhiều remix bị chê | Theo R01–R03: xác minh đúng bản/đoạn từ thành phẩm mới liên quan, thử cùng select, ghi phần đã nghe |
| Dùng lại Ciray quá sớm cho dự án mới | Khảo sát footage/sound lại; bài được duyệt trước chỉ là ứng viên |
| Đoạn 02 Sự Thật Đã Bỏ Quên được xác nhận không lời | Lỗi ở đoạn gửi, không kết luận cả bài không lời; không dùng ASR quảng cáo để xác nhận vocal |
| Giây 09 rối, giây 03–04 crop chặt | R05–R06: kiểm chủ thể và động tác xuyên shot, đổi nguồn khi thiếu nội dung |
| Giây 05 có shot hồ sen lỗi | Bỏ shot, ghi khoảng cấm trong kho và kiểm handles để không kéo lại lỗi |
| Hình kéo sau hết nhạc | R09: rút cảnh phụ/hoàn thiện câu kết; đo stem căn cùng timeline và nghe coda nếu có khả năng |
| Đề nghị phát triển đoạn kèn | Thử đổi mật độ theo cụm, giữ rõ hành động/kết; không khóa shot 0,6–1,2 giây thành công thức |
| Bản 08 lặp và cuối Inso lại có phi tiêu | R07–R08: rà cả nguồn lẫn nội dung trong timeline và các bản gần đây; callback có vai trò |
| Nhắm mắt đầu cho cả 04/08 | Đảo riêng clip mắt đầu, giữ mắt cuối xuôi; kiểm nguồn, vật lý, duration và audio liên kết |
| Bản 19,2 giây bị chê slow vô cớ, title “Song Hành”, nhiều thao tác nhưng dở | Bỏ thao tác không có tác dụng; đối chiếu trải nghiệm mẫu và feedback, không lấy render sạch chứng minh chất lượng |
| Cần demo Discord và path | Đo file thật, đúng bản và path tuyệt đối; không chỉ giao player người dùng không mở được |

Ghi `lỗi/mốc/phiên bản → nguyên nhân → thay đổi → phép kiểm → kết quả`. Nếu tái phạm, tìm vì sao phép kiểm bỏ lọt rồi sửa phép kiểm; không chỉ thêm lời nhắc trùng nghĩa.

## Thiếu sót trong cách học

- Đã đánh giá năng lực bằng tên kỹ thuật/số mẫu thay vì sản phẩm. Chỉ gọi đã thực hành khi có bản thử được kiểm; không suy thành thạo hay editor khá.
- Đã tìm tutorial thay thành phẩm lan truyền và có mẫu ít liên quan chỉ để đủ số. Lọc mức phù hợp trước khi tính số lượng.
- Đã gọi xem vượt phạm vi ảnh. Lượt rà 50 clip sau đó có chuỗi ảnh phủ thời lượng, endpoint và ASR, vẫn chưa phải chuyển động liên tục kèm âm thanh đồng bộ. Không dùng nó xác nhận beat/groove/easing/ducking.
- ASR trên nhạc có câu subscribe chung, nhãn nhạc hoặc mốc vượt file. Gắn cờ phần nghi sai, không dịch/suy nội dung từ kết quả hỏng.
- Clip nhiều view có thể lặp cụm, là compilation, giới thiệu sản phẩm hoặc dùng VFX/broadcast nguồn. Không lấy mọi thuộc tính của clip nổi làm chuẩn hoặc quy mọi hiệu ứng cho uploader.
- Bản thực hành 19,2 giây bị bác không phải bản duyệt và không chứng minh lên trung cấp. Bản duyệt chứng minh kết quả trong một bối cảnh, chưa chứng minh năng lực ổn định mọi thể loại.

## Liên hệ kiến thức

Thử học khoảng giữ trước montage, chữ tương tác trước/sau nhân vật, nối dáng/vật che, motif có vai trò và biến đổi mật độ. Đây là hướng thực hành có điều kiện, không thành kỹ năng đã chứng minh chỉ nhờ quan sát.

Video Crom Creator `https://youtu.be/hXyhwFDPG5Q` có ích ở vòng giao việc → kết quả → góp ý → sửa → đóng gói chỉ dẫn. Transcript/ảnh mốc không chứng minh nghe–nhìn liên tục. Tự động hóa dựng nháp không thay kiểm chất lượng.

Trong Youtube's Brain, tra `wiki/short-giai-tri/` về marker, keyframe, mask, J/L-cut và công cụ; tra nguồn khảo sát 50 thành phẩm để lấy nhận xét có phạm vi rõ. Giữ hồ sơ dài/dữ liệu thô trong dự án, không chép toàn bộ vào skill.
