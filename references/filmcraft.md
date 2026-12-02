# FilmCraft đã thực hành

## Dò công cụ và schema

Tìm CLI qua PATH hoặc nơi cài đặt. Phiên 2026-12-02 dùng FilmCraft 0.21.0 tại `C:\Program Files\FilmCraft\filmcraft-cli.exe`. Kiểm tra lại phiên bản và schema trước khi dùng tham số.

```text
filmcraft-cli --version
filmcraft-cli commands
filmcraft-cli describe timeline.place
filmcraft-cli describe effects.setParam
filmcraft-cli --project edit.fcproj inspect sequence
```

Gửi JSONL qua stdin của subprocess và truyền tham số bằng danh sách đối số. Dùng `--save-as` cho project hoặc phiên bản mới, `--project ... --save run -` cho chỉnh sửa đã lưu. Đọc kết quả và lỗi từng lệnh.

```json
{"id":"file.newSequence","params":{"name":"Short","width":1080,"height":1920,"fps":30,"video":2,"audio":2}}
{"id":"file.import","params":{"paths":["C:\\Media\\source.mp4","C:\\Media\\music.wav"]}}
```

Lấy item ID từ import, clip ID từ kết quả place hoặc inspect. Phiên bản đã thử dùng 254016000000 ticks mỗi giây. Tính ticks từ fps thực hoặc dùng frame/seconds khi schema hỗ trợ.

## Clip, lớp, motion và mask

```json
{"id":"timeline.place","params":{"item":5,"track":"V1","audioTrack":"A1","frame":0,"sourceIn":{"frame":30},"duration":{"frame":60},"video":true,"audio":true,"matchSequence":false}}
{"id":"effects.setParam","params":{"clip":9,"effect":"motion","param":"position","value":[540,960]}}
{"id":"effects.setParam","params":{"clip":9,"effect":"motion","param":"scale","value":194}}
{"id":"masks.add","params":{"clip":12,"effect":"opacity","shape":"rectangle","center":[960,500],"size":[1920,850]}}
```

Giữ kích thước sequence bằng `matchSequence:false`. Đặt nhạc trên track riêng. Khi sao video lên V2 làm bố cục rộng, cho audio bản sao bằng false để giữ một luồng âm thanh gốc.

Các số ví dụ lấy từ nguồn 1920 × 1080 và sequence 1080 × 1920. Đọc anchor/position và render thử trước khi áp dụng hàng loạt. Với anchor nguồn `[960,540]`, có thể bắt đầu từ vị trí `[540 + (960 - x_subject) * scale_factor, 960]`, rồi hiệu chỉnh bằng hình.

Bật keyframe qua `effects.setParam` với `keyframe:true` và `time` theo ticks sequence. Kiểm tra hệ thời gian riêng khi dùng speed/reverse/nested sequence. Đặt bản nền V1 và bản rõ V2, rồi mask vùng cần loại theo tọa độ nguồn đã đo.

Thêm blur bằng `effects.apply`, lấy chỉ số effect mới từ inspect rồi chỉnh tham số. Phiên thực hành dùng `gaussian_blur` và `blurriness`. Chọn mức blur theo bản thử và chi phí render.

## Chuyển cảnh và audio

```json
{"id":"sequence.applyVideoTransition","params":{"clip":9,"effect":"cross_zoom","frames":6,"edge":"in","align":"center"}}
{"id":"sequence.applyAudioTransition","params":{"clip":10,"effect":"constant_power","frames":3,"edge":"in"}}
{"id":"markers.add","params":{"target":"program","time":1524096000000,"name":"Điểm nhấn câu nhạc"}}
```

Chọn chuyển cảnh theo tình huống. Kiểm tra source handles ở mép clip để phát hiện UI hoặc frame lỗi bị lấy thêm.

Khi chuẩn bị audio bằng ffmpeg, dùng giá trị thời gian đầy đủ như `0.5`. Stem nhạc dùng để đo phần đuôi cần cùng gốc thời gian với video. Kiểm tra tín hiệu thật trước khi pad. Chọn loudness theo nơi nhận và kiểm tra phần mix.

## Xuất

```json
{"id":"file.exportMedia","params":{"path":"C:\\Output\\demo.mp4","format":"h264","fps":30,"scale":0.6666667,"bitrateKbps":1400,"audio":true,"loudnessLufs":-16,"wait":true}}
```

Điều chỉnh theo brief. Đọc `offlineMedia`, warnings, frame count và exit code. Chờ xuất hoàn tất trước khi kiểm tra hoặc giao file.

Ước tính tổng bitrate theo `8 * bytes / seconds`, chừa phần cho audio và container, rồi đo dung lượng thực. Ưu tiên MP4 faststart khi công cụ hỗ trợ.

Giữ project và media có thể mở lại. Khi mang sang máy khác, chuẩn bị media và kiểm tra relink. Đánh giá tương đương hiệu ứng trên bản xuất khi trao đổi project giữa công cụ.

## Đảo đoạn mắt đã thử

`clip.speedDuration` nhận `clips`, `speed=100`, `reverse=true`, `ripple=false`, `maintainPitch=true`, `interpolation="frameSampling"`. Đặt trên clip mắt đầu để đảo riêng khoảng nguồn đã chọn, giữ duration và các cut sau nó. CLI có thể cập nhật cả audio liên kết. Khi không muốn tiếng gốc chạy ngược, xử lý hoặc tắt riêng audio đó và giữ nhạc độc lập. Kiểm tra `reverse`, source in/out và frame đầu/giữa/cuối sau xuất.
